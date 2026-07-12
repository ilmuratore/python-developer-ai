from sqlalchemy.orm import Session

from app.core.llm_config import LocalLLMConfig
from app.models.code_memory import CodeMemory
from app.models.concept import Concept
from app.services.ask_service import ask_question
from app.services.conversation_service import ConversationService
from app.services.memory_service import search_memory


class FakeLLMClient:
    def __init__(self):
        self.prompt_received = ""
        self.config = LocalLLMConfig(
            provider="lm_studio",
            base_url="http://localhost:1234/v1",
            model="fake-model",
            temperature=0.2,
            max_tokens=1200,
            timeout_seconds=60,
        )

    def generate(self, prompt: str) -> str:
        self.prompt_received = prompt
        return "Risposta mockata"


def _seed_retrieval_memory(db: Session) -> None:
    db.add(
        Concept(
            name="Funzione",
            domain="Python",
            definition="Blocco di codice riutilizzabile.",
            difficulty="base",
            related_concepts=["parametro"],
            examples=["def saluta(): ..."],
            common_errors=["Dimenticare il return sentinella"],
            teaching_notes=["Spiegare la sentinella con un esempio"],
        )
    )
    db.add_all(
        [
            CodeMemory(
                language="Python",
                topic="sentinella validata",
                code="VALIDATED_SENTINEL = object()",
                explanation="Esempio controllato di valore sentinella.",
                tests=["assert VALIDATED_SENTINEL is VALIDATED_SENTINEL"],
                validated=True,
            ),
            CodeMemory(
                language="Python",
                topic="sentinella non validata",
                code="UNVALIDATED_SENTINEL = object()",
                explanation="Esempio ancora da controllare.",
                tests=[],
                validated=False,
            ),
        ]
    )
    db.commit()


def test_all_consumers_share_the_canonical_text_matches(db_session: Session):
    _seed_retrieval_memory(db_session)
    query = "Spiegami la sentinella"

    inspected = search_memory(db=db_session, query=query)["results"]
    service = ConversationService(llm_client=FakeLLMClient())
    chat_memory = service._retrieve_memory(db=db_session, query=query)
    ask_response = ask_question(db=db_session, question=query)

    assert inspected["concepts"] == chat_memory["concepts"]
    assert [item["id"] for item in chat_memory["code_memories"]] == [
        inspected["code_memories"][0]["id"]
    ]
    assert ask_response.memory_used.concepts == ["Funzione"]
    assert ask_response.memory_used.code_memories == ["sentinella validata"]


def test_chat_never_sends_unvalidated_code_to_the_llm(db_session: Session):
    _seed_retrieval_memory(db_session)
    fake_llm = FakeLLMClient()
    service = ConversationService(llm_client=fake_llm)

    response = service.chat(
        message="Spiegami la sentinella",
        mode="developer",
        db=db_session,
    )

    assert response.answer == "Risposta mockata"
    assert len(response.memory_used.code_memories) == 1
    assert response.memory_used.code_memories[0].validated is True
    assert "VALIDATED_SENTINEL" in fake_llm.prompt_received
    assert "UNVALIDATED_SENTINEL" not in fake_llm.prompt_received


def test_retriever_searches_structured_list_fields(db_session: Session):
    _seed_retrieval_memory(db_session)

    results = search_memory(db=db_session, query="return sentinella")["results"]

    assert [concept["name"] for concept in results["concepts"]] == ["Funzione"]
    assert len(results["code_memories"]) == 2

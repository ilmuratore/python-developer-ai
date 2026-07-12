import pytest
from sqlalchemy.orm import Session

from app.core.llm_config import LocalLLMConfig
from app.models.concept import Concept
from app.models.correction import Correction
from app.services.conversation_service import ConversationService
from app.services.local_llm_client import LocalLLMError


class FakeLLMClient:
    def __init__(self, should_fail: bool = False):
        self.should_fail = should_fail
        self.prompt_received = None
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
        if self.should_fail:
            raise LocalLLMError("local_llm_unavailable", "LLM locale non disponibile")
        return "Risposta mockata"


def test_conversation_service_uses_memory(monkeypatch):
    fake_llm = FakeLLMClient()
    service = ConversationService(llm_client=fake_llm)

    memory = {
        "concepts": [
            {
                "id": 1,
                "name": "Funzione",
                "domain": "Python",
                "definition": "Blocco con def",
                "difficulty": "base",
                "related_concepts": [],
                "examples": [],
                "common_errors": [],
                "teaching_notes": [],
            }
        ],
        "lessons": [],
        "corrections": [],
        "bug_memories": [],
        "code_memories": [],
    }
    monkeypatch.setattr(service, "_retrieve_memory", lambda db, query: memory)

    response = service.chat(message="Spiegami le funzioni", mode="tutor", db=None)

    assert response.answer == "Risposta mockata"
    assert response.intent == "ask_question"
    assert response.memory_used.concepts[0].name == "Funzione"
    assert response.warnings == []
    assert "Funzione" in fake_llm.prompt_received


def test_conversation_service_handles_llm_error(monkeypatch):
    service = ConversationService(llm_client=FakeLLMClient(should_fail=True))
    monkeypatch.setattr(
        service,
        "_retrieve_memory",
        lambda db, query: {
            "concepts": [],
            "lessons": [],
            "corrections": [],
            "bug_memories": [],
            "code_memories": [],
        },
    )

    response = service.chat(message="Spiegami le funzioni", mode="tutor", db=None)

    assert response.answer is None
    assert response.error is not None
    assert response.error.type == "local_llm_unavailable"
    assert response.warnings == [
        "Nessuna memoria persistente rilevante trovata per questa richiesta."
    ]


def test_auto_mode_resolves_architecture_requests(db_session: Session):
    fake_llm = FakeLLMClient()
    service = ConversationService(llm_client=fake_llm)

    response = service.chat(
        message="Progetta l'architettura del sistema",
        mode="auto",
        db=db_session,
    )

    assert response.intent == "design_architecture"
    assert response.mode == "architect"
    assert "trade-off" in fake_llm.prompt_received


@pytest.mark.parametrize(
    ("message", "expected_intent", "endpoint", "model"),
    [
        (
            "Ti insegno che una closure conserva lo stato",
            "learn_concept",
            "POST /concepts",
            Concept,
        ),
        (
            "Ricorda che questa correzione usa sempre return",
            "save_correction",
            "POST /corrections",
            Correction,
        ),
    ],
)
def test_learning_intents_warn_without_persisting(
    db_session: Session,
    message: str,
    expected_intent: str,
    endpoint: str,
    model,
):
    fake_llm = FakeLLMClient()
    service = ConversationService(llm_client=fake_llm)

    response = service.chat(message=message, mode="auto", db=db_session)

    assert response.intent == expected_intent
    assert len(response.warnings) == 2
    persistence_warning = next(
        warning
        for warning in response.warnings
        if "non salva automaticamente" in warning
    )
    assert endpoint in persistence_warning
    assert any(
        "Nessuna memoria persistente" in warning for warning in response.warnings
    )
    assert db_session.query(model).count() == 0
    assert "non dichiarare che un contenuto è stato salvato" in fake_llm.prompt_received

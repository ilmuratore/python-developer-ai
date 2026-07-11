from app.core.llm_config import LocalLLMConfig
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
            {"name": "Funzione", "definition": "Blocco con def", "difficulty": "base"}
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
    assert response.memory_used["concepts"][0]["name"] == "Funzione"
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

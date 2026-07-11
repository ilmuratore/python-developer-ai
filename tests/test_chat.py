from app.database import get_db
from app.main import app
from app.schemas.chat_schema import ChatResponse, LLMInfo
from fastapi.testclient import TestClient


def test_chat_endpoint_returns_answer(monkeypatch):
    from app.services.conversation_service import ConversationService

    def fake_chat(self, *, message, mode, db):
        return ChatResponse(
            answer="Risposta mockata da /chat",
            mode=mode,
            intent="ask_question",
            memory_used={
                "concepts": [],
                "lessons": [],
                "corrections": [],
                "bug_memories": [],
                "code_memories": [],
            },
            llm=LLMInfo(provider="local", engine="lm_studio", model="fake-model"),
        )

    monkeypatch.setattr(ConversationService, "chat", fake_chat)
    app.dependency_overrides[get_db] = lambda: None

    client = TestClient(app)
    response = client.post(
        "/chat", json={"message": "Spiegami le funzioni", "mode": "tutor"}
    )

    app.dependency_overrides.clear()

    assert response.status_code == 200
    data = response.json()
    assert data["answer"] == "Risposta mockata da /chat"
    assert data["mode"] == "tutor"

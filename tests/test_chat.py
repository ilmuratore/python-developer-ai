import pytest
from app.database import get_db
from app.main import app
from app.schemas.chat_schema import ChatError, ChatResponse, LLMInfo
from fastapi.testclient import TestClient
from pydantic import ValidationError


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
    assert data["memory_used"] == {
        "concepts": [],
        "corrections": [],
        "lessons": [],
        "bug_memories": [],
        "code_memories": [],
    }


def test_chat_response_requires_exactly_one_outcome():
    llm = LLMInfo(provider="local", engine="lm_studio", model="fake-model")

    with pytest.raises(ValidationError):
        ChatResponse(
            answer=None,
            mode="tutor",
            intent="ask_question",
            llm=llm,
        )

    with pytest.raises(ValidationError):
        ChatResponse(
            answer="Risposta",
            mode="tutor",
            intent="ask_question",
            llm=llm,
            error=ChatError(type="unexpected", message="Errore"),
        )


def test_chat_openapi_exposes_typed_memory_contract(client: TestClient):
    openapi = client.get("/openapi.json").json()
    schemas = openapi["components"]["schemas"]
    response_schema = schemas["ChatResponse"]

    assert response_schema["properties"]["memory_used"]["$ref"].endswith(
        "/ChatMemoryUsed"
    )
    assert schemas["ChatMemoryUsed"]["properties"]["concepts"]["items"][
        "$ref"
    ].endswith("/ConceptMemory")
    assert schemas["ChatMemoryUsed"]["properties"]["code_memories"]["items"][
        "$ref"
    ].endswith("/CodeMemoryContext")
    assert "single-turn" in openapi["paths"]["/chat"]["post"]["description"]


def test_chat_rejects_persistent_conversation_fields(client: TestClient):
    response = client.post(
        "/chat",
        json={
            "message": "Continuiamo",
            "mode": "tutor",
            "conversation_id": "conversation-123",
            "history": [{"role": "user", "content": "Messaggio precedente"}],
        },
    )

    assert response.status_code == 422
    rejected_fields = {item["loc"][-1] for item in response.json()["detail"]}
    assert rejected_fields == {"conversation_id", "history"}

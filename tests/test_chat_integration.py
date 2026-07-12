import json

import httpx
from fastapi.testclient import TestClient

from app.core.llm_config import LocalLLMConfig
from app.main import app
from app.routes.chat import get_conversation_service
from app.services.conversation_service import ConversationService
from app.services.local_llm_client import LocalLLMClient


def _seed_memory_through_api(client: TestClient) -> None:
    concept = client.post(
        "/concepts",
        json={
            "name": "Funzione",
            "domain": "Python",
            "definition": "Blocco di codice riutilizzabile definito con def.",
            "difficulty": "base",
            "related_concepts": ["parametro", "return"],
            "examples": ["def saluta(): return 'ciao'"],
            "common_errors": ["Confondere print e return"],
            "teaching_notes": ["Mostrare prima una funzione semplice"],
        },
    )
    assert concept.status_code == 201

    correction = client.post(
        "/corrections",
        json={
            "type": "didactic",
            "target": "Funzione",
            "original_response": "Una funzione serve solo a stampare.",
            "correction": "Una funzione può anche restituire un valore.",
            "rule_created": "Distinguere sempre print e return.",
        },
    )
    assert correction.status_code == 201

    for topic, code, validated in [
        ("funzione validata", "def somma(a, b): return a + b", True),
        ("funzione non validata", "def codice_da_non_usare(): ...", False),
    ]:
        response = client.post(
            "/code-memory",
            json={
                "language": "Python",
                "topic": topic,
                "code": code,
                "explanation": "Esempio di funzione per il test di integrazione.",
                "tests": [],
                "validated": validated,
            },
        )
        assert response.status_code == 201


def test_chat_integrates_real_memory_with_mocked_llm_boundary(client: TestClient):
    _seed_memory_through_api(client)

    def llm_handler(request: httpx.Request) -> httpx.Response:
        payload = json.loads(request.content)
        prompt = payload["messages"][1]["content"]

        assert payload["model"] == "integration-model"
        assert "Funzione" in prompt
        assert "Distinguere sempre print e return" in prompt
        assert "def somma(a, b)" in prompt
        assert "codice_da_non_usare" not in prompt

        return httpx.Response(
            200,
            json={
                "choices": [
                    {
                        "message": {"content": "Risposta LLM di integrazione"},
                        "finish_reason": "stop",
                    }
                ]
            },
        )

    config = LocalLLMConfig(
        provider="lm_studio",
        base_url="http://lm-studio.test/v1",
        model="integration-model",
        temperature=0.2,
        max_tokens=1200,
        timeout_seconds=5,
    )
    service = ConversationService(
        llm_client=LocalLLMClient(
            config=config,
            transport=httpx.MockTransport(llm_handler),
        )
    )
    app.dependency_overrides[get_conversation_service] = lambda: service

    response = client.post(
        "/chat",
        json={"message": "Spiegami una funzione", "mode": "tutor"},
    )

    assert response.status_code == 200
    data = response.json()
    assert data["answer"] == "Risposta LLM di integrazione"
    assert data["intent"] == "ask_question"
    assert data["mode"] == "tutor"
    assert data["warnings"] == []
    assert data["error"] is None
    assert data["llm"] == {
        "provider": "local",
        "engine": "lm_studio",
        "model": "integration-model",
    }
    assert [item["name"] for item in data["memory_used"]["concepts"]] == ["Funzione"]
    assert len(data["memory_used"]["corrections"]) == 1
    assert [item["topic"] for item in data["memory_used"]["code_memories"]] == [
        "funzione validata"
    ]

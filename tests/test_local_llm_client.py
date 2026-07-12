import httpx
import pytest

from app.core.llm_config import LocalLLMConfig
from app.services.local_llm_client import LocalLLMClient, LocalLLMError


@pytest.fixture()
def config() -> LocalLLMConfig:
    return LocalLLMConfig(
        provider="lm_studio",
        base_url="http://llm.test/v1",
        model="test-model",
        temperature=0.2,
        max_tokens=1200,
        timeout_seconds=5,
    )


def _client(config: LocalLLMConfig, handler) -> LocalLLMClient:
    return LocalLLMClient(config=config, transport=httpx.MockTransport(handler))


def test_local_llm_client_generates_openai_compatible_answer(config):
    def handler(request: httpx.Request) -> httpx.Response:
        assert request.url.path == "/v1/chat/completions"
        assert b'"model":"test-model"' in request.content
        return httpx.Response(
            200,
            json={
                "choices": [
                    {
                        "message": {"content": " Risposta generata "},
                        "finish_reason": "stop",
                    }
                ]
            },
        )

    assert _client(config, handler).generate("Prompt") == "Risposta generata"


@pytest.mark.parametrize(
    ("response", "expected_type"),
    [
        (
            httpx.Response(404, json={"error": {"message": "Model not found"}}),
            "local_llm_model_unavailable",
        ),
        (
            httpx.Response(400, json={"error": {"message": "Context length exceeded"}}),
            "local_llm_context_length_exceeded",
        ),
        (
            httpx.Response(413, text="request too large"),
            "local_llm_context_length_exceeded",
        ),
        (httpx.Response(500, text="failure"), "local_llm_http_error"),
    ],
)
def test_local_llm_client_maps_http_errors(config, response, expected_type):
    client = _client(config, lambda _request: response)

    with pytest.raises(LocalLLMError) as raised:
        client.generate("Prompt")

    assert raised.value.error_type == expected_type


@pytest.mark.parametrize(
    ("exception_factory", "expected_type"),
    [
        (
            lambda request: httpx.ReadTimeout("timeout", request=request),
            "local_llm_timeout",
        ),
        (
            lambda request: httpx.ConnectError("offline", request=request),
            "local_llm_unavailable",
        ),
        (
            lambda request: httpx.ReadError("read failed", request=request),
            "local_llm_request_error",
        ),
    ],
)
def test_local_llm_client_maps_request_errors(config, exception_factory, expected_type):
    def handler(request: httpx.Request):
        raise exception_factory(request)

    with pytest.raises(LocalLLMError) as raised:
        _client(config, handler).generate("Prompt")

    assert raised.value.error_type == expected_type


@pytest.mark.parametrize(
    ("response", "expected_type"),
    [
        (httpx.Response(200, text="not-json"), "local_llm_invalid_json"),
        (httpx.Response(200, json=[]), "local_llm_invalid_payload"),
        (httpx.Response(200, json={"choices": []}), "local_llm_invalid_payload"),
        (
            httpx.Response(
                200,
                json={
                    "choices": [
                        {
                            "message": {"content": "Risposta parziale"},
                            "finish_reason": "length",
                        }
                    ]
                },
            ),
            "local_llm_token_limit",
        ),
        (
            httpx.Response(
                200,
                json={
                    "choices": [
                        {"message": {"content": "   "}, "finish_reason": "stop"}
                    ]
                },
            ),
            "local_llm_empty_response",
        ),
    ],
)
def test_local_llm_client_rejects_invalid_or_incomplete_responses(
    config, response, expected_type
):
    client = _client(config, lambda _request: response)

    with pytest.raises(LocalLLMError) as raised:
        client.generate("Prompt")

    assert raised.value.error_type == expected_type


def test_extract_answer_remains_tolerant_for_non_throwing_inspection():
    assert LocalLLMClient._extract_answer({"choices": []}) == ""

from app.services.local_llm_client import LocalLLMClient


def test_local_llm_client_extracts_openai_compatible_answer():
    data = {"choices": [{"message": {"content": "Risposta generata"}}]}

    assert LocalLLMClient._extract_answer(data) == "Risposta generata"


def test_local_llm_client_returns_empty_string_for_invalid_payload():
    assert LocalLLMClient._extract_answer({"choices": []}) == ""

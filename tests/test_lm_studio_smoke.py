import os

import httpx
import pytest

from app.core.llm_config import get_local_llm_config
from app.services.local_llm_client import LocalLLMClient, LocalLLMError

pytestmark = pytest.mark.integration

if os.getenv("RUN_LM_STUDIO_SMOKE") != "1":
    pytest.skip(
        "Imposta RUN_LM_STUDIO_SMOKE=1 per eseguire lo smoke test LM Studio.",
        allow_module_level=True,
    )


def test_configured_model_is_available_and_generates_text():
    config = get_local_llm_config()

    try:
        response = httpx.get(
            f"{config.base_url}/models",
            timeout=config.timeout_seconds,
        )
        response.raise_for_status()
        payload = response.json()
    except (httpx.HTTPError, ValueError) as exc:
        pytest.fail(f"LM Studio models endpoint non disponibile: {exc}")

    assert isinstance(payload, dict)
    models = payload.get("data")
    assert isinstance(models, list)
    model_ids = {model.get("id") for model in models if isinstance(model, dict)}
    assert config.model in model_ids, (
        f"Il modello configurato '{config.model}' non è tra i modelli esposti "
        "da LM Studio."
    )

    try:
        answer = LocalLLMClient(config=config).generate(
            "Rispondi in italiano con una sola parola non vuota."
        )
    except LocalLLMError as exc:
        pytest.fail(f"Generazione LM Studio fallita: {exc.error_type}: {exc.message}")

    assert answer.strip()

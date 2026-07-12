import os

import pytest

from app.core import llm_config

LLM_ENV_KEYS = (
    "LOCAL_LLM_PROVIDER",
    "LOCAL_LLM_BASE_URL",
    "LOCAL_LLM_MODEL",
    "LOCAL_LLM_TEMPERATURE",
    "LOCAL_LLM_MAX_TOKENS",
    "LOCAL_LLM_TIMEOUT_SECONDS",
)


@pytest.fixture(autouse=True)
def clean_llm_environment():
    original = {key: os.environ[key] for key in LLM_ENV_KEYS if key in os.environ}
    for key in LLM_ENV_KEYS:
        os.environ.pop(key, None)

    yield

    for key in LLM_ENV_KEYS:
        os.environ.pop(key, None)
    os.environ.update(original)


def test_config_automatically_loads_project_env_file(tmp_path, monkeypatch):
    env_file = tmp_path / ".env"
    env_file.write_text(
        "\n".join(
            [
                "LOCAL_LLM_PROVIDER=lm_studio",
                "LOCAL_LLM_BASE_URL=http://localhost:9999/v1/",
                "LOCAL_LLM_MODEL=model-from-dotenv",
                "LOCAL_LLM_TEMPERATURE=0.4",
                "LOCAL_LLM_MAX_TOKENS=2048",
                "LOCAL_LLM_TIMEOUT_SECONDS=90",
            ]
        ),
        encoding="utf-8",
    )
    monkeypatch.setattr(llm_config, "PROJECT_ENV_FILE", env_file)

    config = llm_config.get_local_llm_config()

    assert config.provider == "lm_studio"
    assert config.base_url == "http://localhost:9999/v1"
    assert config.model == "model-from-dotenv"
    assert config.temperature == 0.4
    assert config.max_tokens == 2048
    assert config.timeout_seconds == 90


def test_process_environment_has_priority_over_dotenv(tmp_path, monkeypatch):
    env_file = tmp_path / ".env"
    env_file.write_text("LOCAL_LLM_MODEL=model-from-dotenv\n", encoding="utf-8")
    monkeypatch.setattr(llm_config, "PROJECT_ENV_FILE", env_file)
    monkeypatch.setenv("LOCAL_LLM_MODEL", "model-from-process")

    config = llm_config.get_local_llm_config()

    assert config.model == "model-from-process"
    assert os.environ["LOCAL_LLM_MODEL"] == "model-from-process"

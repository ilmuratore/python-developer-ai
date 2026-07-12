import os
from dataclasses import dataclass
from pathlib import Path

from dotenv import load_dotenv

PROJECT_ENV_FILE = Path(__file__).resolve().parents[2] / ".env"


@dataclass(frozen=True)
class LocalLLMConfig:
    provider: str
    base_url: str
    model: str
    temperature: float
    max_tokens: int
    timeout_seconds: float


def get_local_llm_config() -> LocalLLMConfig:
    load_dotenv(dotenv_path=PROJECT_ENV_FILE, override=False)

    return LocalLLMConfig(
        provider=os.getenv("LOCAL_LLM_PROVIDER", "lm_studio"),
        base_url=os.getenv("LOCAL_LLM_BASE_URL", "http://localhost:1234/v1").rstrip(
            "/"
        ),
        model=os.getenv("LOCAL_LLM_MODEL", "qwen2.5-coder-7b-instruct"),
        temperature=float(os.getenv("LOCAL_LLM_TEMPERATURE", "0.2")),
        max_tokens=int(os.getenv("LOCAL_LLM_MAX_TOKENS", "1200")),
        timeout_seconds=float(os.getenv("LOCAL_LLM_TIMEOUT_SECONDS", "60")),
    )

from __future__ import annotations

from dataclasses import dataclass

import httpx

from app.core.llm_config import LocalLLMConfig, get_local_llm_config


@dataclass
class LocalLLMError(Exception):

    error_type: str
    message: str


class LocalLLMClient:

    def __init__(self, config: LocalLLMConfig | None = None) -> None:
        self.config = config or get_local_llm_config()

    def generate(self, prompt: str) -> str:

        payload = {
            "model": self.config.model,
            "messages": [
                {
                    "role": "system",
                    "content": "Sei Python Developer AI Evolutivo. Rispondi in italiano tecnico, chiaro e diretto.",
                },
                {"role": "user", "content": prompt},
            ],
            "temperature": self.config.temperature,
            "max_tokens": self.config.max_tokens,
        }

        url = f"{self.config.base_url}/chat/completions"

        try:
            with httpx.Client(timeout=self.config.timeout_seconds) as client:
                response = client.post(url, json=payload)
                response.raise_for_status()
        except httpx.TimeoutException as exc:
            raise LocalLLMError(
                "local_llm_timeout",
                "Il modello locale ha impiegato troppo tempo a rispondere.",
            ) from exc
        except httpx.ConnectError as exc:
            raise LocalLLMError(
                "local_llm_unavailable",
                "Il server LLM locale non risponde. Verifica che LM Studio sia avviato.",
            ) from exc
        except httpx.HTTPStatusError as exc:
            raise LocalLLMError(
                "local_llm_http_error",
                f"Il server LLM locale ha restituito HTTP {exc.response.status_code}.",
            ) from exc
        except httpx.RequestError as exc:
            raise LocalLLMError(
                "local_llm_request_error",
                "Errore di comunicazione con il server LLM locale.",
            ) from exc

        data = response.json()
        answer = self._extract_answer(data)
        if not answer:
            raise LocalLLMError(
                "local_llm_empty_response",
                "Il modello locale ha restituito una risposta vuota.",
            )

        return answer

    @staticmethod
    def _extract_answer(data: dict) -> str:
        choices = data.get("choices") or []
        if not choices:
            return ""

        first_choice = choices[0] or {}
        message = first_choice.get("message") or {}
        content = message.get("content")
        if isinstance(content, str):
            return content.strip()

        text = first_choice.get("text")
        if isinstance(text, str):
            return text.strip()

        return ""

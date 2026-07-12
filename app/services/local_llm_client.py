from __future__ import annotations

from dataclasses import dataclass
from typing import Any

import httpx

from app.core.llm_config import LocalLLMConfig, get_local_llm_config


@dataclass
class LocalLLMError(Exception):
    error_type: str
    message: str


class LocalLLMClient:
    def __init__(
        self,
        config: LocalLLMConfig | None = None,
        *,
        transport: httpx.BaseTransport | None = None,
    ) -> None:
        self.config = config or get_local_llm_config()
        self.transport = transport

    def generate(self, prompt: str) -> str:
        payload = {
            "model": self.config.model,
            "messages": [
                {
                    "role": "system",
                    "content": (
                        "Sei Python Developer AI Evolutivo. "
                        "Rispondi in italiano tecnico, chiaro e diretto."
                    ),
                },
                {"role": "user", "content": prompt},
            ],
            "temperature": self.config.temperature,
            "max_tokens": self.config.max_tokens,
        }
        url = f"{self.config.base_url}/chat/completions"

        try:
            with httpx.Client(
                timeout=self.config.timeout_seconds,
                transport=self.transport,
            ) as client:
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
            raise self._map_http_error(exc.response) from exc
        except httpx.RequestError as exc:
            raise LocalLLMError(
                "local_llm_request_error",
                "Errore di comunicazione con il server LLM locale.",
            ) from exc

        data = self._decode_json(response)
        first_choice = self._first_choice(data)
        finish_reason = first_choice.get("finish_reason")
        if finish_reason in {"length", "max_tokens"}:
            raise LocalLLMError(
                "local_llm_token_limit",
                "La risposta del modello è stata interrotta dal limite di token.",
            )

        answer = self._extract_answer(data)
        if not answer:
            raise LocalLLMError(
                "local_llm_empty_response",
                "Il modello locale ha restituito una risposta vuota.",
            )
        return answer

    @staticmethod
    def _decode_json(response: httpx.Response) -> dict[str, Any]:
        try:
            data = response.json()
        except ValueError as exc:
            raise LocalLLMError(
                "local_llm_invalid_json",
                "Il server LLM locale ha restituito JSON non valido.",
            ) from exc

        if not isinstance(data, dict):
            raise LocalLLMError(
                "local_llm_invalid_payload",
                "Il server LLM locale ha restituito un payload inatteso.",
            )
        return data

    @staticmethod
    def _first_choice(data: dict[str, Any]) -> dict[str, Any]:
        choices = data.get("choices")
        if not isinstance(choices, list) or not choices:
            raise LocalLLMError(
                "local_llm_invalid_payload",
                "La risposta LLM non contiene una scelta valida.",
            )

        first_choice = choices[0]
        if not isinstance(first_choice, dict):
            raise LocalLLMError(
                "local_llm_invalid_payload",
                "La risposta LLM contiene una scelta in formato inatteso.",
            )
        return first_choice

    @classmethod
    def _extract_answer(cls, data: dict[str, Any]) -> str:
        try:
            first_choice = cls._first_choice(data)
        except LocalLLMError:
            return ""

        message = first_choice.get("message")
        if isinstance(message, dict):
            content = message.get("content")
            if isinstance(content, str):
                return content.strip()

        text = first_choice.get("text")
        if isinstance(text, str):
            return text.strip()
        return ""

    @classmethod
    def _map_http_error(cls, response: httpx.Response) -> LocalLLMError:
        detail = cls._error_detail(response).casefold()

        if response.status_code in {400, 404} and any(
            marker in detail
            for marker in ("model", "not found", "not loaded", "load a model")
        ):
            return LocalLLMError(
                "local_llm_model_unavailable",
                "Il modello configurato non è disponibile in LM Studio.",
            )

        if response.status_code == 413 or any(
            marker in detail
            for marker in ("context length", "context window", "too many tokens")
        ):
            return LocalLLMError(
                "local_llm_context_length_exceeded",
                "Il prompt supera la finestra di contesto del modello locale.",
            )

        return LocalLLMError(
            "local_llm_http_error",
            f"Il server LLM locale ha restituito HTTP {response.status_code}.",
        )

    @staticmethod
    def _error_detail(response: httpx.Response) -> str:
        try:
            payload = response.json()
        except ValueError:
            return response.text

        if isinstance(payload, dict):
            error = payload.get("error")
            if isinstance(error, dict):
                return str(error.get("message", ""))
            if isinstance(error, str):
                return error
            return str(payload.get("message", ""))
        return str(payload)

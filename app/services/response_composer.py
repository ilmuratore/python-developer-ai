"""Compose API responses for the /chat endpoint."""

from app.core.llm_config import LocalLLMConfig
from app.schemas.chat_schema import (
    ChatError,
    ChatMode,
    ChatResponse,
    IntentName,
    LLMInfo,
)
from app.services.local_llm_client import LocalLLMError
from app.services.text_memory_retriever import MemoryResults


class ResponseComposer:

    def success(
        self,
        *,
        answer: str,
        mode: ChatMode,
        intent: IntentName,
        memory_used: MemoryResults,
        config: LocalLLMConfig,
        warnings: list[str] | None = None,
    ) -> ChatResponse:
        return ChatResponse(
            answer=answer,
            mode=mode,
            intent=intent,
            memory_used=memory_used,
            llm=LLMInfo(provider="local", engine=config.provider, model=config.model),
            warnings=warnings or [],
            error=None,
        )

    def llm_error(
        self,
        *,
        error: LocalLLMError,
        mode: ChatMode,
        intent: IntentName,
        memory_used: MemoryResults,
        config: LocalLLMConfig,
        warnings: list[str] | None = None,
    ) -> ChatResponse:
        return ChatResponse(
            answer=None,
            mode=mode,
            intent=intent,
            memory_used=memory_used,
            llm=LLMInfo(provider="local", engine=config.provider, model=config.model),
            warnings=warnings or [],
            error=ChatError(type=error.error_type, message=error.message),
        )

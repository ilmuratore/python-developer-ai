"""Conversation orchestration for M02."""

from __future__ import annotations

from sqlalchemy.orm import Session

from app.core.llm_config import get_local_llm_config
from app.schemas.chat_schema import ChatMode, ChatResponse, IntentName
from app.services.intent_analyzer import IntentAnalyzer
from app.services.local_llm_client import LocalLLMClient, LocalLLMError
from app.services.prompt_builder import PromptBuilder
from app.services.response_composer import ResponseComposer
from app.services.text_memory_retriever import MemoryResults, TextMemoryRetriever


class ConversationService:
    def __init__(
        self,
        *,
        intent_analyzer: IntentAnalyzer | None = None,
        prompt_builder: PromptBuilder | None = None,
        llm_client: LocalLLMClient | None = None,
        response_composer: ResponseComposer | None = None,
        memory_retriever: TextMemoryRetriever | None = None,
    ) -> None:
        self.intent_analyzer = intent_analyzer or IntentAnalyzer()
        self.prompt_builder = prompt_builder or PromptBuilder()
        self.llm_client = llm_client or LocalLLMClient()
        self.response_composer = response_composer or ResponseComposer()
        self.memory_retriever = memory_retriever or TextMemoryRetriever()
        self.config = (
            self.llm_client.config
            if hasattr(self.llm_client, "config")
            else get_local_llm_config()
        )

    def chat(self, *, message: str, mode: ChatMode, db: Session) -> ChatResponse:
        intent = self.intent_analyzer.analyze(message)
        resolved_mode = self._resolve_mode(mode, intent)
        memory_used = self._retrieve_memory(db=db, query=message)
        warnings = [
            *self._intent_warnings(intent),
            *self._memory_warnings(memory_used),
        ]

        prompt = self.prompt_builder.build(
            user_message=message,
            mode=resolved_mode,
            intent=intent,
            memory=memory_used,
        )

        try:
            answer = self.llm_client.generate(prompt)
        except LocalLLMError as error:
            return self.response_composer.llm_error(
                error=error,
                mode=resolved_mode,
                intent=intent,
                memory_used=memory_used,
                config=self.config,
                warnings=warnings,
            )

        return self.response_composer.success(
            answer=answer,
            mode=resolved_mode,
            intent=intent,
            memory_used=memory_used,
            config=self.config,
            warnings=warnings,
        )

    @staticmethod
    def _intent_warnings(intent: IntentName) -> list[str]:
        warnings = {
            "learn_concept": (
                "Intento learn_concept rilevato: M02 non salva automaticamente "
                "contenuti dal testo libero. Usa POST /concepts con dati strutturati."
            ),
            "save_correction": (
                "Intento save_correction rilevato: M02 non salva automaticamente "
                "contenuti dal testo libero. Usa POST /corrections con dati strutturati."
            ),
        }
        warning = warnings.get(intent)
        return [warning] if warning else []

    @staticmethod
    def _memory_warnings(memory_used: MemoryResults) -> list[str]:
        if any(memory_used.values()):
            return []
        return ["Nessuna memoria persistente rilevante trovata per questa richiesta."]

    def _resolve_mode(self, mode: ChatMode, intent: IntentName) -> ChatMode:
        if mode != "auto":
            return mode

        mapping: dict[IntentName, ChatMode] = {
            "learn_concept": "student",
            "ask_question": "tutor",
            "explain_code": "tutor",
            "write_code": "developer",
            "debug_code": "debugger",
            "generate_tests": "tester",
            "review_code": "reviewer",
            "design_architecture": "architect",
            "save_correction": "student",
            "unknown": "tutor",
        }
        return mapping.get(intent, "tutor")

    def _retrieve_memory(self, *, db: Session, query: str) -> MemoryResults:
        return self.memory_retriever.retrieve(
            db=db,
            query=query,
            validated_code_only=True,
        )

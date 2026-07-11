"""Conversation orchestration for M02."""

from __future__ import annotations

from typing import Any

from sqlalchemy import or_
from sqlalchemy.orm import Session

from app.core.llm_config import get_local_llm_config
from app.schemas.chat_schema import ChatMode, ChatResponse, IntentName
from app.services.intent_analyzer import IntentAnalyzer
from app.services.local_llm_client import LocalLLMClient, LocalLLMError
from app.services.prompt_builder import PromptBuilder
from app.services.response_composer import ResponseComposer


class ConversationService:

    def __init__(
        self,
        *,
        intent_analyzer: IntentAnalyzer | None = None,
        prompt_builder: PromptBuilder | None = None,
        llm_client: LocalLLMClient | None = None,
        response_composer: ResponseComposer | None = None,
    ) -> None:
        self.intent_analyzer = intent_analyzer or IntentAnalyzer()
        self.prompt_builder = prompt_builder or PromptBuilder()
        self.llm_client = llm_client or LocalLLMClient()
        self.response_composer = response_composer or ResponseComposer()
        self.config = (
            self.llm_client.config
            if hasattr(self.llm_client, "config")
            else get_local_llm_config()
        )

    def chat(self, *, message: str, mode: ChatMode, db: Session) -> ChatResponse:
        intent = self.intent_analyzer.analyze(message)
        resolved_mode = self._resolve_mode(mode, intent)
        memory_used = self._retrieve_memory(db=db, query=message)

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
            )

        return self.response_composer.success(
            answer=answer,
            mode=resolved_mode,
            intent=intent,
            memory_used=memory_used,
            config=self.config,
        )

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
            "save_correction": "student",
            "unknown": "tutor",
        }
        return mapping.get(intent, "tutor")

    def _retrieve_memory(self, *, db: Session, query: str) -> dict[str, list[Any]]:

        return {
            "concepts": self._search_concepts(db, query),
            "lessons": self._search_lessons(db, query),
            "corrections": self._search_corrections(db, query),
            "bug_memories": self._search_bug_memories(db, query),
            "code_memories": self._search_code_memories(db, query),
        }

    @staticmethod
    def _tokens(query: str) -> list[str]:
        cleaned = "".join(char.lower() if char.isalnum() else " " for char in query)
        tokens = [token for token in cleaned.split() if len(token) >= 3]
        return tokens[:8]

    def _search_concepts(self, db: Session, query: str) -> list[dict[str, Any]]:
        try:
            from app.models.concept import Concept
        except Exception:
            return []

        filters = []
        for token in self._tokens(query):
            filters.extend(
                [
                    Concept.name.ilike(f"%{token}%"),
                    Concept.definition.ilike(f"%{token}%"),
                    Concept.domain.ilike(f"%{token}%"),
                ]
            )

        if not filters:
            return []

        rows = db.query(Concept).filter(or_(*filters)).limit(5).all()
        return [
            {
                "id": row.id,
                "name": row.name,
                "domain": row.domain,
                "definition": row.definition,
                "difficulty": row.difficulty,
            }
            for row in rows
        ]

    def _search_lessons(self, db: Session, query: str) -> list[dict[str, Any]]:
        try:
            from app.models.lesson import Lesson
        except Exception:
            return []

        filters = []
        for token in self._tokens(query):
            filters.extend(
                [Lesson.title.ilike(f"%{token}%"), Lesson.content.ilike(f"%{token}%")]
            )

        if not filters:
            return []

        rows = db.query(Lesson).filter(or_(*filters)).limit(5).all()
        return [
            {
                "id": row.id,
                "title": row.title,
                "content": row.content,
                "level": getattr(row, "level", None),
            }
            for row in rows
        ]

    def _search_corrections(self, db: Session, query: str) -> list[dict[str, Any]]:
        try:
            from app.models.correction import Correction
        except Exception:
            return []

        filters = []
        for token in self._tokens(query):
            filters.extend(
                [
                    Correction.target.ilike(f"%{token}%"),
                    Correction.correction.ilike(f"%{token}%"),
                    Correction.rule_created.ilike(f"%{token}%"),
                ]
            )

        if not filters:
            return []

        rows = db.query(Correction).filter(or_(*filters)).limit(5).all()
        return [
            {
                "id": row.id,
                "type": row.type,
                "target": row.target,
                "correction": row.correction,
                "rule_created": row.rule_created,
            }
            for row in rows
        ]

    def _search_bug_memories(self, db: Session, query: str) -> list[dict[str, Any]]:
        try:
            from app.models.bug_memory import BugMemory
        except Exception:
            return []

        filters = []
        for token in self._tokens(query):
            filters.extend(
                [
                    BugMemory.error_type.ilike(f"%{token}%"),
                    BugMemory.message.ilike(f"%{token}%"),
                    BugMemory.cause.ilike(f"%{token}%"),
                    BugMemory.solution.ilike(f"%{token}%"),
                ]
            )

        if not filters:
            return []

        rows = db.query(BugMemory).filter(or_(*filters)).limit(5).all()
        return [
            {
                "id": row.id,
                "error_type": row.error_type,
                "message": row.message,
                "cause": row.cause,
                "solution": row.solution,
            }
            for row in rows
        ]

    def _search_code_memories(self, db: Session, query: str) -> list[dict[str, Any]]:
        try:
            from app.models.code_memory import CodeMemory
        except Exception:
            return []

        filters = []
        for token in self._tokens(query):
            filters.extend(
                [
                    CodeMemory.topic.ilike(f"%{token}%"),
                    CodeMemory.code.ilike(f"%{token}%"),
                    CodeMemory.explanation.ilike(f"%{token}%"),
                ]
            )

        if not filters:
            return []

        rows = db.query(CodeMemory).filter(or_(*filters)).limit(5).all()
        return [
            {
                "id": row.id,
                "language": row.language,
                "topic": row.topic,
                "code": row.code,
                "explanation": row.explanation,
                "validated": row.validated,
            }
            for row in rows
        ]

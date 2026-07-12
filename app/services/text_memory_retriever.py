"""Canonical text retrieval for all M01/M02 memory consumers."""

from __future__ import annotations

import re
from collections.abc import Callable
from typing import Any

from sqlalchemy.orm import Session

from app.models.bug_memory import BugMemory
from app.models.code_memory import CodeMemory
from app.models.concept import Concept
from app.models.correction import Correction
from app.models.lesson import Lesson

MemoryResults = dict[str, list[dict[str, Any]]]

STOP_WORDS = {
    "a",
    "che",
    "chi",
    "come",
    "con",
    "cos",
    "cosa",
    "da",
    "di",
    "dimmi",
    "dove",
    "e",
    "è",
    "fammi",
    "fra",
    "gli",
    "i",
    "il",
    "in",
    "la",
    "le",
    "lo",
    "o",
    "per",
    "perche",
    "perché",
    "python",
    "quando",
    "spiega",
    "spiegami",
    "su",
    "tra",
    "un",
    "una",
    "uno",
}


class TextMemoryRetriever:
    """Search every memory type with one deterministic text strategy."""

    def retrieve(
        self,
        *,
        db: Session,
        query: str,
        validated_code_only: bool = False,
    ) -> MemoryResults:
        terms = self._terms(query)

        if not terms:
            return self.empty_results()

        concepts = db.query(Concept).order_by(Concept.id.asc()).all()
        corrections = db.query(Correction).order_by(Correction.id.asc()).all()
        lessons = db.query(Lesson).order_by(Lesson.id.asc()).all()
        bug_memories = db.query(BugMemory).order_by(BugMemory.id.asc()).all()

        code_query = db.query(CodeMemory)
        if validated_code_only:
            code_query = code_query.filter(CodeMemory.validated.is_(True))
        code_memories = code_query.order_by(CodeMemory.id.asc()).all()

        return {
            "concepts": self._matched(
                concepts,
                terms,
                lambda item: (
                    item.name,
                    item.domain,
                    item.definition,
                    item.difficulty,
                    item.related_concepts,
                    item.examples,
                    item.common_errors,
                    item.teaching_notes,
                ),
                self._serialize_concept,
            ),
            "corrections": self._matched(
                corrections,
                terms,
                lambda item: (
                    item.type,
                    item.target,
                    item.original_response,
                    item.correction,
                    item.rule_created,
                ),
                self._serialize_correction,
            ),
            "lessons": self._matched(
                lessons,
                terms,
                lambda item: (item.title, item.content, item.level),
                self._serialize_lesson,
            ),
            "bug_memories": self._matched(
                bug_memories,
                terms,
                lambda item: (
                    item.error_type,
                    item.message,
                    item.cause,
                    item.solution,
                    item.related_concepts,
                ),
                self._serialize_bug_memory,
            ),
            "code_memories": self._matched(
                code_memories,
                terms,
                lambda item: (
                    item.language,
                    item.topic,
                    item.code,
                    item.explanation,
                    item.tests,
                ),
                self._serialize_code_memory,
            ),
        }

    @staticmethod
    def empty_results() -> MemoryResults:
        return {
            "concepts": [],
            "corrections": [],
            "lessons": [],
            "bug_memories": [],
            "code_memories": [],
        }

    @staticmethod
    def _terms(query: str) -> list[str]:
        words = re.findall(r"\w+", query.casefold(), flags=re.UNICODE)
        terms = []
        for word in words:
            if len(word) < 3 or word in STOP_WORDS or word in terms:
                continue
            terms.append(word)
        return terms

    @classmethod
    def _matched(
        cls,
        rows: list[Any],
        terms: list[str],
        searchable_values: Callable[[Any], tuple[Any, ...]],
        serializer: Callable[[Any], dict[str, Any]],
    ) -> list[dict[str, Any]]:
        return [
            serializer(row)
            for row in rows
            if cls._contains_any(searchable_values(row), terms)
        ]

    @classmethod
    def _contains_any(cls, values: tuple[Any, ...], terms: list[str]) -> bool:
        text = " ".join(cls._flatten_text(value) for value in values).casefold()
        return any(term in text for term in terms)

    @staticmethod
    def _flatten_text(value: Any) -> str:
        if value is None:
            return ""
        if isinstance(value, list):
            return " ".join(str(item) for item in value)
        return str(value)

    @staticmethod
    def _serialize_concept(item: Concept) -> dict[str, Any]:
        return {
            "id": item.id,
            "name": item.name,
            "domain": item.domain,
            "definition": item.definition,
            "difficulty": item.difficulty,
            "related_concepts": item.related_concepts,
            "examples": item.examples,
            "common_errors": item.common_errors,
            "teaching_notes": item.teaching_notes,
        }

    @staticmethod
    def _serialize_correction(item: Correction) -> dict[str, Any]:
        return {
            "id": item.id,
            "type": item.type,
            "target": item.target,
            "original_response": item.original_response,
            "correction": item.correction,
            "rule_created": item.rule_created,
        }

    @staticmethod
    def _serialize_lesson(item: Lesson) -> dict[str, Any]:
        return {
            "id": item.id,
            "title": item.title,
            "concept_id": item.concept_id,
            "content": item.content,
            "level": item.level,
        }

    @staticmethod
    def _serialize_bug_memory(item: BugMemory) -> dict[str, Any]:
        return {
            "id": item.id,
            "error_type": item.error_type,
            "message": item.message,
            "cause": item.cause,
            "solution": item.solution,
            "related_concepts": item.related_concepts,
        }

    @staticmethod
    def _serialize_code_memory(item: CodeMemory) -> dict[str, Any]:
        return {
            "id": item.id,
            "language": item.language,
            "topic": item.topic,
            "code": item.code,
            "explanation": item.explanation,
            "tests": item.tests,
            "validated": item.validated,
        }

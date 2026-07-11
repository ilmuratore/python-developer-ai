from sqlalchemy.orm import Session

from app.models.bug_memory import BugMemory
from app.models.code_memory import CodeMemory
from app.models.concept import Concept
from app.models.correction import Correction
from app.models.lesson import Lesson


def _normalize(value: str) -> str:
    return value.lower().strip()


def _text_contains(value: str | None, query: str) -> bool:
    if value is None:
        return False

    return query in value.lower()


def _list_contains(values: list[str] | None, query: str) -> bool:
    if not values:
        return False

    return any(query in value.lower() for value in values)


def _serialize_concept(concept: Concept) -> dict:
    return {
        "id": concept.id,
        "name": concept.name,
        "domain": concept.domain,
        "definition": concept.definition,
        "difficulty": concept.difficulty,
        "related_concepts": concept.related_concepts,
        "examples": concept.examples,
        "common_errors": concept.common_errors,
        "teaching_notes": concept.teaching_notes,
    }


def _serialize_correction(correction: Correction) -> dict:
    return {
        "id": correction.id,
        "type": correction.type,
        "target": correction.target,
        "original_response": correction.original_response,
        "correction": correction.correction,
        "rule_created": correction.rule_created,
    }


def _serialize_lesson(lesson: Lesson) -> dict:
    return {
        "id": lesson.id,
        "title": lesson.title,
        "concept_id": lesson.concept_id,
        "content": lesson.content,
        "level": lesson.level,
    }


def _serialize_bug_memory(bug_memory: BugMemory) -> dict:
    return {
        "id": bug_memory.id,
        "error_type": bug_memory.error_type,
        "message": bug_memory.message,
        "cause": bug_memory.cause,
        "solution": bug_memory.solution,
        "related_concepts": bug_memory.related_concepts,
    }


def _serialize_code_memory(code_memory: CodeMemory) -> dict:
    return {
        "id": code_memory.id,
        "language": code_memory.language,
        "topic": code_memory.topic,
        "code": code_memory.code,
        "explanation": code_memory.explanation,
        "tests": code_memory.tests,
        "validated": code_memory.validated,
    }


def get_memory_overview(db: Session) -> dict:
    return {
        "counts": {
            "concepts": db.query(Concept).count(),
            "corrections": db.query(Correction).count(),
            "lessons": db.query(Lesson).count(),
            "bug_memories": db.query(BugMemory).count(),
            "code_memories": db.query(CodeMemory).count(),
        },
        "message": "Memory overview generated successfully",
    }


def search_memory(db: Session, query: str) -> dict:
    normalized_query = _normalize(query)

    concepts = db.query(Concept).order_by(Concept.id.asc()).all()
    corrections = db.query(Correction).order_by(Correction.id.asc()).all()
    lessons = db.query(Lesson).order_by(Lesson.id.asc()).all()
    bug_memories = db.query(BugMemory).order_by(BugMemory.id.asc()).all()
    code_memories = db.query(CodeMemory).order_by(CodeMemory.id.asc()).all()

    matched_concepts = [
        concept
        for concept in concepts
        if _text_contains(concept.name, normalized_query)
        or _text_contains(concept.domain, normalized_query)
        or _text_contains(concept.definition, normalized_query)
        or _text_contains(concept.difficulty, normalized_query)
        or _list_contains(concept.related_concepts, normalized_query)
        or _list_contains(concept.examples, normalized_query)
        or _list_contains(concept.common_errors, normalized_query)
        or _list_contains(concept.teaching_notes, normalized_query)
    ]

    matched_corrections = [
        correction
        for correction in corrections
        if _text_contains(correction.type, normalized_query)
        or _text_contains(correction.target, normalized_query)
        or _text_contains(correction.original_response, normalized_query)
        or _text_contains(correction.correction, normalized_query)
        or _text_contains(correction.rule_created, normalized_query)
    ]

    matched_lessons = [
        lesson
        for lesson in lessons
        if _text_contains(lesson.title, normalized_query)
        or _text_contains(lesson.content, normalized_query)
        or _text_contains(lesson.level, normalized_query)
    ]

    matched_bug_memories = [
        bug_memory
        for bug_memory in bug_memories
        if _text_contains(bug_memory.error_type, normalized_query)
        or _text_contains(bug_memory.message, normalized_query)
        or _text_contains(bug_memory.cause, normalized_query)
        or _text_contains(bug_memory.solution, normalized_query)
        or _list_contains(bug_memory.related_concepts, normalized_query)
    ]

    matched_code_memories = [
        code_memory
        for code_memory in code_memories
        if _text_contains(code_memory.language, normalized_query)
        or _text_contains(code_memory.topic, normalized_query)
        or _text_contains(code_memory.code, normalized_query)
        or _text_contains(code_memory.explanation, normalized_query)
        or _list_contains(code_memory.tests, normalized_query)
    ]

    return {
        "query": query,
        "results_count": {
            "concepts": len(matched_concepts),
            "corrections": len(matched_corrections),
            "lessons": len(matched_lessons),
            "bug_memories": len(matched_bug_memories),
            "code_memories": len(matched_code_memories),
        },
        "results": {
            "concepts": [_serialize_concept(concept) for concept in matched_concepts],
            "corrections": [
                _serialize_correction(correction)
                for correction in matched_corrections
            ],
            "lessons": [_serialize_lesson(lesson) for lesson in matched_lessons],
            "bug_memories": [
                _serialize_bug_memory(bug_memory)
                for bug_memory in matched_bug_memories
            ],
            "code_memories": [
                _serialize_code_memory(code_memory)
                for code_memory in matched_code_memories
            ],
        },
    }
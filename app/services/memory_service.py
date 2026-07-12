from sqlalchemy.orm import Session

from app.models.concept import Concept
from app.models.correction import Correction
from app.models.lesson import Lesson
from app.models.bug_memory import BugMemory
from app.models.code_memory import CodeMemory
from app.services.text_memory_retriever import TextMemoryRetriever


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
    results = TextMemoryRetriever().retrieve(db=db, query=query)

    return {
        "query": query,
        "results_count": {
            memory_type: len(items) for memory_type, items in results.items()
        },
        "results": results,
    }

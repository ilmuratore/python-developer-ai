from sqlalchemy.orm import Session

from app.models.bug_memory import BugMemory
from app.schemas.bug_memory_schema import BugMemoryCreate


def create_bug_memory(
    db: Session,
    bug_memory_data: BugMemoryCreate,
) -> BugMemory:
    bug_memory = BugMemory(**bug_memory_data.model_dump())

    db.add(bug_memory)
    db.commit()
    db.refresh(bug_memory)

    return bug_memory


def get_bug_memories(db: Session) -> list[BugMemory]:
    return db.query(BugMemory).order_by(BugMemory.id.asc()).all()


def get_bug_memory_by_id(
    db: Session,
    bug_memory_id: int,
) -> BugMemory | None:
    return db.query(BugMemory).filter(BugMemory.id == bug_memory_id).first()

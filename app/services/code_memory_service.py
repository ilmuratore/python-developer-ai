from sqlalchemy.orm import Session

from app.models.code_memory import CodeMemory
from app.schemas.code_memory_schema import CodeMemoryCreate


def create_code_memory(
    db: Session,
    code_memory_data: CodeMemoryCreate,
) -> CodeMemory:
    code_memory = CodeMemory(**code_memory_data.model_dump())

    db.add(code_memory)
    db.commit()
    db.refresh(code_memory)

    return code_memory


def get_code_memories(db: Session) -> list[CodeMemory]:
    return db.query(CodeMemory).order_by(CodeMemory.id.asc()).all()


def get_code_memory_by_id(
    db: Session,
    code_memory_id: int,
) -> CodeMemory | None:
    return db.query(CodeMemory).filter(CodeMemory.id == code_memory_id).first()

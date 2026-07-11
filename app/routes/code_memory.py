from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.database import get_db
from app.schemas.code_memory_schema import CodeMemoryCreate, CodeMemoryRead
from app.services.code_memory_service import (
    create_code_memory,
    get_code_memories,
    get_code_memory_by_id,
)

router = APIRouter(
    prefix="/code-memory",
    tags=["Code Memory"],
)


@router.post(
    "",
    response_model=CodeMemoryRead,
    status_code=status.HTTP_201_CREATED,
)
def create_new_code_memory(
    code_memory_data: CodeMemoryCreate,
    db: Session = Depends(get_db),
):
    return create_code_memory(
        db=db,
        code_memory_data=code_memory_data,
    )


@router.get(
    "",
    response_model=list[CodeMemoryRead],
)
def read_code_memories(db: Session = Depends(get_db)):
    return get_code_memories(db=db)


@router.get(
    "/{code_memory_id}",
    response_model=CodeMemoryRead,
)
def read_code_memory(
    code_memory_id: int,
    db: Session = Depends(get_db),
):
    code_memory = get_code_memory_by_id(
        db=db,
        code_memory_id=code_memory_id,
    )

    if code_memory is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Code memory not found",
        )

    return code_memory

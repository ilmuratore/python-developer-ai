from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.database import get_db
from app.schemas.bug_memory_schema import BugMemoryCreate, BugMemoryRead
from app.services.bug_memory_service import (
    create_bug_memory,
    get_bug_memories,
    get_bug_memory_by_id,
)

router = APIRouter(
    prefix="/bug-memory",
    tags=["Bug Memory"],
)


@router.post(
    "",
    response_model=BugMemoryRead,
    status_code=status.HTTP_201_CREATED,
)
def create_new_bug_memory(
    bug_memory_data: BugMemoryCreate,
    db: Session = Depends(get_db),
):
    return create_bug_memory(
        db=db,
        bug_memory_data=bug_memory_data,
    )


@router.get(
    "",
    response_model=list[BugMemoryRead],
)
def read_bug_memories(db: Session = Depends(get_db)):
    return get_bug_memories(db=db)


@router.get(
    "/{bug_memory_id}",
    response_model=BugMemoryRead,
)
def read_bug_memory(
    bug_memory_id: int,
    db: Session = Depends(get_db),
):
    bug_memory = get_bug_memory_by_id(
        db=db,
        bug_memory_id=bug_memory_id,
    )

    if bug_memory is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Bug memory not found",
        )

    return bug_memory

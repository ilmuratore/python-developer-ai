from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session

from app.database import get_db
from app.services.memory_service import get_memory_overview, search_memory

router = APIRouter(
    prefix="/memory",
    tags=["Memory"],
)


@router.get("")
def read_memory_overview(db: Session = Depends(get_db)):
    return get_memory_overview(db=db)


@router.get("/search")
def search_memory_endpoint(
    q: str = Query(..., min_length=1),
    db: Session = Depends(get_db),
):
    return search_memory(
        db=db,
        query=q,
    )

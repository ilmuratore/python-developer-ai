from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database import get_db
from app.schemas.ask_schema import AskRequest, AskResponse
from app.services.ask_service import ask_question

router = APIRouter(
    prefix="/ask",
    tags=["Ask"],
)


@router.post(
    "",
    response_model=AskResponse,
)
def ask(
    ask_request: AskRequest,
    db: Session = Depends(get_db),
):
    return ask_question(
        db=db,
        question=ask_request.question,
    )

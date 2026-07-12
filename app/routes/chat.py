from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database import get_db
from app.schemas.chat_schema import ChatRequest, ChatResponse
from app.services.conversation_service import ConversationService

router = APIRouter(prefix="/chat", tags=["chat"])


def get_conversation_service() -> ConversationService:
    return ConversationService()


@router.post(
    "",
    response_model=ChatResponse,
    summary="Esegue una singola interazione con l'assistente locale",
    description=(
        "Endpoint single-turn: usa soltanto il messaggio corrente e la memoria "
        "persistente M01. M02 non conserva cronologia, conversation_id, obiettivi "
        "o stato tra chiamate successive."
    ),
)
def chat(
    request: ChatRequest,
    db: Session = Depends(get_db),
    service: ConversationService = Depends(get_conversation_service),
) -> ChatResponse:
    return service.chat(message=request.message, mode=request.mode, db=db)

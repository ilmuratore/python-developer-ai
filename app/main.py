from collections.abc import AsyncIterator
from contextlib import asynccontextmanager

from fastapi import Depends, FastAPI, status
from fastapi.responses import JSONResponse
from sqlalchemy import text
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.orm import Session

import app.models  # noqa: F401 - register SQLAlchemy models on Base.metadata
from app.database import Base, engine, get_db
from app.routes.ask import router as ask_router
from app.routes.bug_memory import router as bug_memory_router
from app.routes.chat import router as chat_router
from app.routes.code_memory import router as code_memory_router
from app.routes.concepts import router as concepts_router
from app.routes.corrections import router as corrections_router
from app.routes.lessons import router as lessons_router
from app.routes.memory import router as memory_router
from app.schemas.health_schema import HealthResponse

PROJECT_NAME = "Python Developer AI Evolutivo"
MILESTONE = "M02"


@asynccontextmanager
async def lifespan(_: FastAPI) -> AsyncIterator[None]:
    Base.metadata.create_all(bind=engine)
    yield


app = FastAPI(
    title=PROJECT_NAME,
    description="M02 - Local AI Layer e Conversation Manager single-turn",
    version="0.2.0",
    lifespan=lifespan,
)

app.include_router(concepts_router)
app.include_router(corrections_router)
app.include_router(lessons_router)
app.include_router(bug_memory_router)
app.include_router(code_memory_router)
app.include_router(memory_router)
app.include_router(ask_router)
app.include_router(chat_router)


@app.get("/")
def root():
    return {
        "message": PROJECT_NAME,
        "milestone": "M02 - Local AI Layer e Conversation Manager single-turn",
        "version": app.version,
    }


@app.get(
    "/health",
    response_model=HealthResponse,
    responses={
        status.HTTP_503_SERVICE_UNAVAILABLE: {
            "model": HealthResponse,
            "description": "Database non disponibile.",
        }
    },
)
def health_check(db: Session = Depends(get_db)) -> HealthResponse | JSONResponse:
    try:
        db.execute(text("SELECT 1"))
    except SQLAlchemyError:
        payload = HealthResponse(
            status="error",
            project=PROJECT_NAME,
            milestone=MILESTONE,
            database="unavailable",
        )
        return JSONResponse(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            content=payload.model_dump(),
        )

    return HealthResponse(
        status="ok",
        project=PROJECT_NAME,
        milestone=MILESTONE,
        database="connected",
    )

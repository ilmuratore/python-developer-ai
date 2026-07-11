from fastapi import FastAPI

import app.models  # noqa: F401 - register SQLAlchemy models on Base.metadata

from app.database import Base, engine
from app.routes.ask import router as ask_router
from app.routes.bug_memory import router as bug_memory_router
from app.routes.code_memory import router as code_memory_router
from app.routes.concepts import router as concepts_router
from app.routes.corrections import router as corrections_router
from app.routes.lessons import router as lessons_router
from app.routes.memory import router as memory_router
from app.routes import chat

app = FastAPI(
    title="Python Developer AI Evolutivo",
    description="M01 - Memory Core MVP",
    version="0.1.0",
)


@app.on_event("startup")
def on_startup():
    Base.metadata.create_all(bind=engine)


app.include_router(concepts_router)
app.include_router(corrections_router)
app.include_router(lessons_router)
app.include_router(bug_memory_router)
app.include_router(code_memory_router)
app.include_router(memory_router)
app.include_router(ask_router)
app.include_router(chat.router)


@app.get("/")
def root():
    return {
        "message": "Python Developer AI Evolutivo",
        "milestone": "M01 - Memory Core MVP",
    }


@app.get("/health")
def health_check():
    return {
        "status": "ok",
        "project": "Python Developer AI Evolutivo",
        "milestone": "M01",
        "database": "connected",
    }

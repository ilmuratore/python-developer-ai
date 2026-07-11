from typing import Any, Literal

from pydantic import BaseModel, Field

ChatMode = Literal[
    "auto",
    "student",
    "tutor",
    "developer",
    "tester",
    "debugger",
    "reviewer",
    "architect",
]

IntentName = Literal[
    "learn_concept",
    "ask_question",
    "explain_code",
    "write_code",
    "debug_code",
    "generate_tests",
    "review_code",
    "save_correction",
    "unknown",
]


class ChatRequest(BaseModel):
    message: str = Field(
        ..., min_length=1, description="User message to send to the assistant."
    )
    mode: ChatMode = Field(
        default="auto", description="Operational mode for the assistant."
    )


class LLMInfo(BaseModel):
    provider: str
    engine: str
    model: str


class ChatError(BaseModel):
    type: str
    message: str


class ChatResponse(BaseModel):
    answer: str | None
    mode: ChatMode
    intent: IntentName
    memory_used: dict[str, list[Any]] = Field(default_factory=dict)
    llm: LLMInfo | None = None
    warnings: list[str] = Field(default_factory=list)
    error: ChatError | None = None

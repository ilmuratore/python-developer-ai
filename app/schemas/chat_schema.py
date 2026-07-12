from typing import Literal, Self

from pydantic import BaseModel, ConfigDict, Field, model_validator

from app.schemas.correction_schema import CorrectionType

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
    "design_architecture",
    "save_correction",
    "unknown",
]


class ChatRequest(BaseModel):
    """One independent M02 interaction; conversation history is not accepted."""

    message: str = Field(
        ...,
        min_length=1,
        description=(
            "Messaggio corrente dell'utente. Ogni richiesta M02 è indipendente "
            "e non include cronologia conversazionale."
        ),
    )
    mode: ChatMode = Field(
        default="auto", description="Modalità operativa richiesta o automatica."
    )

    model_config = ConfigDict(
        extra="forbid",
        json_schema_extra={
            "examples": [{"message": "Spiegami le funzioni in Python", "mode": "tutor"}]
        },
    )


class ConceptMemory(BaseModel):
    id: int
    name: str
    domain: str
    definition: str
    difficulty: str
    related_concepts: list[str] = Field(default_factory=list)
    examples: list[str] = Field(default_factory=list)
    common_errors: list[str] = Field(default_factory=list)
    teaching_notes: list[str] = Field(default_factory=list)


class CorrectionMemory(BaseModel):
    id: int
    type: CorrectionType
    target: str
    original_response: str
    correction: str
    rule_created: str


class LessonMemory(BaseModel):
    id: int
    title: str
    concept_id: int | None
    content: str
    level: str


class BugMemoryContext(BaseModel):
    id: int
    error_type: str
    message: str
    cause: str
    solution: str
    related_concepts: list[str] = Field(default_factory=list)


class CodeMemoryContext(BaseModel):
    id: int
    language: str
    topic: str
    code: str
    explanation: str
    tests: list[str] = Field(default_factory=list)
    validated: bool


class ChatMemoryUsed(BaseModel):
    concepts: list[ConceptMemory] = Field(default_factory=list)
    corrections: list[CorrectionMemory] = Field(default_factory=list)
    lessons: list[LessonMemory] = Field(default_factory=list)
    bug_memories: list[BugMemoryContext] = Field(default_factory=list)
    code_memories: list[CodeMemoryContext] = Field(default_factory=list)

    model_config = ConfigDict(extra="forbid")


class LLMInfo(BaseModel):
    provider: Literal["local"]
    engine: str
    model: str

    model_config = ConfigDict(extra="forbid")


class ChatError(BaseModel):
    type: str
    message: str

    model_config = ConfigDict(extra="forbid")


class ChatResponse(BaseModel):
    answer: str | None
    mode: ChatMode
    intent: IntentName
    memory_used: ChatMemoryUsed = Field(default_factory=ChatMemoryUsed)
    llm: LLMInfo
    warnings: list[str] = Field(default_factory=list)
    error: ChatError | None = None

    model_config = ConfigDict(extra="forbid")

    @model_validator(mode="after")
    def validate_outcome(self) -> Self:
        if self.answer is None and self.error is None:
            raise ValueError("La risposta deve contenere answer oppure error.")
        if self.answer is not None and self.error is not None:
            raise ValueError("La risposta non può contenere sia answer sia error.")
        return self

from pydantic import BaseModel, Field


class AskRequest(BaseModel):
    question: str = Field(..., min_length=3)


class MemoryUsed(BaseModel):
    concepts: list[str] = Field(default_factory=list)
    corrections: list[str] = Field(default_factory=list)
    lessons: list[str] = Field(default_factory=list)
    code_memories: list[str] = Field(default_factory=list)
    bug_memories: list[str] = Field(default_factory=list)


class AskResponse(BaseModel):
    answer: str
    memory_used: MemoryUsed

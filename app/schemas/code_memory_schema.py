from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field


class CodeMemoryBase(BaseModel):
    language: str = Field(default="Python", min_length=2, max_length=80)
    topic: str = Field(..., min_length=2, max_length=120)

    code: str = Field(..., min_length=3)
    explanation: str = Field(..., min_length=5)
    tests: list[str] = Field(default_factory=list)

    validated: bool = False


class CodeMemoryCreate(CodeMemoryBase):
    pass


class CodeMemoryRead(CodeMemoryBase):
    id: int
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)

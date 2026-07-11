from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field


class BugMemoryBase(BaseModel):
    error_type: str = Field(..., min_length=2, max_length=120)
    message: str = Field(..., min_length=3)
    cause: str = Field(..., min_length=5)
    solution: str = Field(..., min_length=5)

    related_concepts: list[str] = Field(default_factory=list)


class BugMemoryCreate(BugMemoryBase):
    pass


class BugMemoryRead(BugMemoryBase):
    id: int
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)

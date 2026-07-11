from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field


class LessonBase(BaseModel):
    title: str = Field(..., min_length=2, max_length=160)
    concept_id: int | None = None
    content: str = Field(..., min_length=5)
    level: str = Field(default="base", min_length=2, max_length=40)


class LessonCreate(LessonBase):
    pass


class LessonUpdate(BaseModel):
    title: str | None = Field(default=None, min_length=2, max_length=160)
    concept_id: int | None = None
    content: str | None = Field(default=None, min_length=5)
    level: str | None = Field(default=None, min_length=2, max_length=40)


class LessonRead(LessonBase):
    id: int
    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(from_attributes=True)

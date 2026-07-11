from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field


class ConceptBase(BaseModel):
    name: str = Field(..., min_length=2, max_length=120)
    domain: str = Field(default="Python", min_length=2, max_length=80)
    definition: str = Field(..., min_length=5)
    difficulty: str = Field(default="base", min_length=2, max_length=40)

    related_concepts: list[str] = Field(default_factory=list)
    examples: list[str] = Field(default_factory=list)
    common_errors: list[str] = Field(default_factory=list)
    teaching_notes: list[str] = Field(default_factory=list)


class ConceptCreate(ConceptBase):
    pass


class ConceptUpdate(BaseModel):
    name: str | None = Field(default=None, min_length=2, max_length=120)
    domain: str | None = Field(default=None, min_length=2, max_length=80)
    definition: str | None = Field(default=None, min_length=5)
    difficulty: str | None = Field(default=None, min_length=2, max_length=40)

    related_concepts: list[str] | None = None
    examples: list[str] | None = None
    common_errors: list[str] | None = None
    teaching_notes: list[str] | None = None


class ConceptRead(ConceptBase):
    id: int
    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(from_attributes=True)

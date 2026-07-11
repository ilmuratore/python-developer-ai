from datetime import datetime
from typing import Literal

from pydantic import BaseModel, ConfigDict, Field


CorrectionType = Literal[
    "conceptual",
    "technical",
    "code",
    "didactic",
    "architectural",
    "style",
    "security",
    "performance",
]


class CorrectionBase(BaseModel):
    type: CorrectionType
    target: str = Field(..., min_length=2, max_length=120)

    original_response: str = Field(..., min_length=5)
    correction: str = Field(..., min_length=5)
    rule_created: str = Field(..., min_length=5)


class CorrectionCreate(CorrectionBase):
    pass


class CorrectionRead(CorrectionBase):
    id: int
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)
from typing import Literal

from pydantic import BaseModel, ConfigDict


class HealthResponse(BaseModel):
    status: Literal["ok", "error"]
    project: Literal["Python Developer AI Evolutivo"]
    milestone: Literal["M02"]
    database: Literal["connected", "unavailable"]

    model_config = ConfigDict(extra="forbid")

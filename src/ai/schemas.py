from __future__ import annotations

from pydantic import BaseModel, ConfigDict, Field


class AnomalyReport(BaseModel):
    model_config = ConfigDict(extra="forbid")

    risk_score: int = Field(ge=0, le=100)
    flags: list[str]
    explanation: str

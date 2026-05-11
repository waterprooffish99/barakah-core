from __future__ import annotations

from typing import Optional
from uuid import UUID

from pydantic import BaseModel, ConfigDict, Field

from src.user.models import KYCStatus, RiskLevel


class UserCreate(BaseModel):
    model_config = ConfigDict(extra="forbid")

    name: str = Field(min_length=1, max_length=255)
    cnic: str = Field(min_length=5, max_length=32)
    password: str = Field(min_length=8, max_length=128)
    risk_level: RiskLevel = Field(default=RiskLevel.LOW)
    kyc_status: KYCStatus = Field(default=KYCStatus.PENDING)


class UserRead(BaseModel):
    model_config = ConfigDict(extra="forbid", from_attributes=True)

    id: UUID
    name: str
    cnic: str
    risk_level: RiskLevel
    kyc_status: KYCStatus


class UserUpdate(BaseModel):
    model_config = ConfigDict(extra="forbid")

    name: Optional[str] = Field(default=None, min_length=1, max_length=255)
    cnic: Optional[str] = Field(default=None, min_length=5, max_length=32)
    risk_level: Optional[RiskLevel] = None
    kyc_status: Optional[KYCStatus] = None

from __future__ import annotations

from uuid import UUID

from pydantic import BaseModel, ConfigDict

from src.account.models import AccountType


class AccountCreate(BaseModel):
    model_config = ConfigDict(extra="forbid")

    account_type: AccountType


class AccountRead(BaseModel):
    model_config = ConfigDict(extra="forbid", from_attributes=True)

    id: UUID
    user_id: UUID
    account_type: AccountType
    balance: float
    zakat_eligible: bool

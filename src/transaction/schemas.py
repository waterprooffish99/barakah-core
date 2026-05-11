from __future__ import annotations

from decimal import Decimal
from uuid import UUID

from pydantic import BaseModel, ConfigDict, Field


class TransactionCreate(BaseModel):
    model_config = ConfigDict(extra="forbid")

    from_account: UUID
    to_account: UUID
    amount: Decimal = Field(gt=0)
    merchant_category_code: str | None = Field(default=None, max_length=16)


class TransactionRead(BaseModel):
    model_config = ConfigDict(extra="forbid", from_attributes=True)

    id: UUID
    from_account: UUID
    to_account: UUID
    amount: Decimal
    merchant_category_code: str | None
    shariah_cleared: bool

from __future__ import annotations

from datetime import datetime
from decimal import Decimal
from uuid import UUID

from pydantic import BaseModel, ConfigDict, Field, model_validator


class LedgerEntryCreate(BaseModel):
    model_config = ConfigDict(extra="forbid")

    transaction_id: UUID
    debit_account: UUID | None = None
    credit_account: UUID | None = None
    amount: Decimal = Field(gt=0)
    asset_reference: str = Field(min_length=1, max_length=255)
    timestamp: datetime | None = None

    @model_validator(mode="after")
    def validate_counterparty_legs(self) -> "LedgerEntryCreate":
        if self.debit_account is None and self.credit_account is None:
            raise ValueError("Either debit_account or credit_account must be provided")
        return self


class LedgerEntryRead(BaseModel):
    model_config = ConfigDict(extra="forbid", from_attributes=True)

    id: UUID
    transaction_id: UUID
    debit_account: UUID | None
    credit_account: UUID | None
    amount: Decimal
    asset_reference: str
    timestamp: datetime

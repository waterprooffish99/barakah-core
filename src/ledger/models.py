from __future__ import annotations

from datetime import UTC, datetime
from decimal import Decimal
from uuid import UUID, uuid4

from sqlalchemy import Column, DateTime, Numeric
from sqlmodel import Field, SQLModel


class LedgerEntry(SQLModel, table=True):
    id: UUID = Field(default_factory=uuid4, primary_key=True, index=True)
    transaction_id: UUID = Field(index=True)
    debit_account: UUID | None = Field(default=None, foreign_key="account.id", index=True)
    credit_account: UUID | None = Field(default=None, foreign_key="account.id", index=True)
    amount: Decimal = Field(sa_column=Column(Numeric(18, 2), nullable=False))
    asset_reference: str = Field(min_length=1, max_length=255, index=True)
    timestamp: datetime = Field(
        default_factory=lambda: datetime.now(UTC),
        sa_column=Column(DateTime(timezone=True), nullable=False),
    )

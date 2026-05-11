from __future__ import annotations

from decimal import Decimal
from uuid import UUID, uuid4

from sqlalchemy import Column, Numeric
from sqlmodel import Field, SQLModel


class Transaction(SQLModel, table=True):
    id: UUID = Field(default_factory=uuid4, primary_key=True, index=True)
    from_account: UUID = Field(foreign_key="account.id", index=True)
    to_account: UUID = Field(foreign_key="account.id", index=True)
    amount: Decimal = Field(sa_column=Column(Numeric(18, 2), nullable=False))
    merchant_category_code: str | None = Field(default=None, max_length=16)
    shariah_cleared: bool = Field(default=False)

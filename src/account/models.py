from __future__ import annotations

from datetime import datetime
from enum import StrEnum
from uuid import UUID, uuid4

from sqlalchemy import Column, DateTime
from sqlmodel import Field, SQLModel


class AccountType(StrEnum):
    AMANAH = "AMANAH"
    MUDARABAH = "MUDARABAH"


class Account(SQLModel, table=True):
    id: UUID = Field(default_factory=uuid4, primary_key=True, index=True)
    user_id: UUID = Field(foreign_key="user.id", index=True)
    account_type: AccountType
    balance: float = Field(default=0.0, ge=0.0)
    zakat_eligible: bool = Field(default=False)
    hawl_start_date: datetime | None = Field(
        default=None,
        sa_column=Column(DateTime(timezone=True), nullable=True),
    )

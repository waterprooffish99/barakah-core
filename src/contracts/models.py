from __future__ import annotations

from decimal import Decimal
from enum import StrEnum
from uuid import UUID, uuid4

from sqlalchemy import Column, Numeric
from sqlmodel import Field, SQLModel


class ContractType(StrEnum):
    MURABAHA = "MURABAHA"


class ContractStatus(StrEnum):
    DRAFT = "DRAFT"
    ACTIVE = "ACTIVE"
    SETTLED = "SETTLED"
    DEFAULTED = "DEFAULTED"


class Contract(SQLModel, table=True):
    id: UUID = Field(default_factory=uuid4, primary_key=True, index=True)
    user_id: UUID = Field(foreign_key="user.id", index=True)
    type: ContractType = Field(default=ContractType.MURABAHA)
    asset_description: str = Field(min_length=1, max_length=500)
    cost_price: Decimal = Field(sa_column=Column(Numeric(18, 2), nullable=False))
    profit_margin: Decimal = Field(sa_column=Column(Numeric(18, 2), nullable=False))
    selling_price: Decimal = Field(sa_column=Column(Numeric(18, 2), nullable=False))
    status: ContractStatus = Field(default=ContractStatus.DRAFT)

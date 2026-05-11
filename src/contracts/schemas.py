from __future__ import annotations

from decimal import Decimal
from uuid import UUID

from pydantic import BaseModel, ConfigDict, Field

from src.contracts.models import ContractStatus, ContractType


class ContractCreate(BaseModel):
    model_config = ConfigDict(extra="forbid")

    asset_description: str = Field(min_length=1, max_length=500)
    cost_price: Decimal = Field(gt=0)
    profit_margin: Decimal = Field(ge=0)


class ContractRead(BaseModel):
    model_config = ConfigDict(extra="forbid", from_attributes=True)

    id: UUID
    user_id: UUID
    type: ContractType
    asset_description: str
    cost_price: Decimal
    profit_margin: Decimal
    selling_price: Decimal
    status: ContractStatus

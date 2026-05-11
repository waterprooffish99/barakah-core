from __future__ import annotations

from decimal import Decimal
from uuid import UUID

from pydantic import BaseModel, ConfigDict, Field


class ZakatStatusRead(BaseModel):
    model_config = ConfigDict(extra="forbid")

    account_id: UUID
    is_eligible: bool
    days_held: int = Field(ge=0)
    current_balance: Decimal
    mock_nisab_met: bool
    zakat_liability_amount: Decimal

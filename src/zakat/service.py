from __future__ import annotations

from datetime import UTC, datetime
from decimal import Decimal

from src.account.models import Account
from src.zakat.schemas import ZakatStatusRead

MOCK_NISAB_THRESHOLD = Decimal("500.00")
LUNAR_HAWL_DAYS = 354
ZAKAT_RATE = Decimal("0.025")
ZERO_AMOUNT = Decimal("0.00")


def calculate_zakat_status(account: Account) -> ZakatStatusRead:
    now = datetime.now(UTC)
    balance = Decimal(str(account.balance)).quantize(Decimal("0.01"))

    days_held = 0
    if account.hawl_start_date is not None:
        hawl_start_date = account.hawl_start_date
        if hawl_start_date.tzinfo is None:
            hawl_start_date = hawl_start_date.replace(tzinfo=UTC)

        days_held = (now - hawl_start_date).days
        if days_held < 0:
            days_held = 0

    mock_nisab_met = balance >= MOCK_NISAB_THRESHOLD
    is_eligible = account.zakat_eligible and account.hawl_start_date is not None

    if is_eligible and days_held >= LUNAR_HAWL_DAYS and mock_nisab_met:
        zakat_liability_amount = (balance * ZAKAT_RATE).quantize(Decimal("0.01"))
    else:
        zakat_liability_amount = ZERO_AMOUNT

    return ZakatStatusRead(
        account_id=account.id,
        is_eligible=is_eligible,
        days_held=days_held,
        current_balance=balance,
        mock_nisab_met=mock_nisab_met,
        zakat_liability_amount=zakat_liability_amount,
    )

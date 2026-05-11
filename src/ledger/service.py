from __future__ import annotations

from decimal import Decimal

from sqlmodel import Session

from src.common.exceptions import ImmutableLedgerViolation, LedgerImbalanceError
from src.ledger.models import LedgerEntry
from src.ledger.schemas import LedgerEntryCreate


def _debit_credit_totals(entries: list[LedgerEntryCreate]) -> tuple[Decimal, Decimal]:
    debit_total = Decimal("0")
    credit_total = Decimal("0")

    for entry in entries:
        if entry.debit_account is not None:
            debit_total += entry.amount
        if entry.credit_account is not None:
            credit_total += entry.amount

    return debit_total, credit_total


def record_double_entry(*, session: Session, entries: list[LedgerEntryCreate]) -> list[LedgerEntry]:
    if not entries:
        raise ImmutableLedgerViolation("At least one ledger entry is required")

    debit_total, credit_total = _debit_credit_totals(entries)
    if debit_total != credit_total:
        raise LedgerImbalanceError(
            f"Unbalanced ledger batch: debits={debit_total} credits={credit_total}"
        )

    created_entries: list[LedgerEntry] = []

    # Atomic append-only insert block: all rows persist together or none persist.
    with session.begin_nested():
        for payload in entries:
            data = {
                "transaction_id": payload.transaction_id,
                "debit_account": payload.debit_account,
                "credit_account": payload.credit_account,
                "amount": payload.amount,
                "asset_reference": payload.asset_reference,
            }
            if payload.timestamp is not None:
                data["timestamp"] = payload.timestamp

            entry = LedgerEntry(
                **data,
            )
            session.add(entry)
            created_entries.append(entry)

    session.commit()
    for entry in created_entries:
        session.refresh(entry)

    return created_entries

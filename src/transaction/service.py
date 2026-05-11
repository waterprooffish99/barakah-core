from __future__ import annotations

from uuid import uuid4

from sqlmodel import Session, select

from src.account.models import Account
from src.compliance.engine import ShariahEngine
from src.ledger.schemas import LedgerEntryCreate
from src.ledger.service import record_double_entry
from src.transaction.models import Transaction
from src.transaction.schemas import TransactionCreate


class TransactionOwnershipError(ValueError):
    """Raised when a user attempts to transfer from an account they do not own."""


def process_transfer(*, session: Session, actor_user_id, payload: TransactionCreate) -> Transaction:
    # 1) Verify transfer ownership.
    from_account = session.exec(select(Account).where(Account.id == payload.from_account)).first()
    if from_account is None or from_account.user_id != actor_user_id:
        raise TransactionOwnershipError("FROM_ACCOUNT_OWNERSHIP_VIOLATION")

    # 2) Screen raw payload with Shariah gatekeeper.
    shariah_payload = payload.model_dump(mode="json")
    shariah_payload["mcc"] = payload.merchant_category_code
    ShariahEngine().screen_transaction_payload(shariah_payload)

    # 3) Construct balanced debit/credit ledger entries.
    tx_id = uuid4()
    ledger_entries = [
        LedgerEntryCreate(
            transaction_id=tx_id,
            debit_account=payload.from_account,
            credit_account=None,
            amount=payload.amount,
            asset_reference=str(tx_id),
        ),
        LedgerEntryCreate(
            transaction_id=tx_id,
            debit_account=None,
            credit_account=payload.to_account,
            amount=payload.amount,
            asset_reference=str(tx_id),
        ),
    ]

    # 4) Persist immutable double-entry ledger.
    record_double_entry(session=session, entries=ledger_entries)

    # 5) Persist transaction with explicit Shariah clearance.
    transaction = Transaction(
        id=tx_id,
        from_account=payload.from_account,
        to_account=payload.to_account,
        amount=payload.amount,
        merchant_category_code=payload.merchant_category_code,
        shariah_cleared=True,
    )
    session.add(transaction)
    session.commit()
    session.refresh(transaction)
    return transaction

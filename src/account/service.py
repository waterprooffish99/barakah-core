from __future__ import annotations

from datetime import UTC, datetime
from uuid import UUID

from sqlmodel import Session, select

from src.account.models import Account, AccountType
from src.account.schemas import AccountCreate


def create_account_for_user(*, session: Session, user_id: UUID, payload: AccountCreate) -> Account:
    zakat_eligible = payload.account_type == AccountType.MUDARABAH
    hawl_start_date = datetime.now(UTC) if zakat_eligible else None

    # Balance is always created at zero; only ledger flows can mutate it later.
    account = Account(
        user_id=user_id,
        account_type=payload.account_type,
        balance=0.0,
        zakat_eligible=zakat_eligible,
        hawl_start_date=hawl_start_date,
    )
    session.add(account)
    session.commit()
    session.refresh(account)
    return account


def get_user_accounts(*, session: Session, user_id: UUID) -> list[Account]:
    statement = select(Account).where(Account.user_id == user_id)
    return list(session.exec(statement).all())

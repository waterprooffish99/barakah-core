from __future__ import annotations

from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException, status
from sqlmodel import Session, select

from src.account.models import Account
from src.auth.dependencies import get_current_user
from src.common.database import get_db_session
from src.user.models import User
from src.zakat.schemas import ZakatStatusRead
from src.zakat.service import calculate_zakat_status

router = APIRouter(tags=["Zakat"])


@router.get("/zakat/status/{account_id}", response_model=ZakatStatusRead)
def get_zakat_status(
    account_id: UUID,
    session: Session = Depends(get_db_session),
    current_user: User = Depends(get_current_user),
) -> ZakatStatusRead:
    account = session.exec(
        select(Account).where(Account.id == account_id, Account.user_id == current_user.id)
    ).first()

    if account is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Account not found")

    return calculate_zakat_status(account)

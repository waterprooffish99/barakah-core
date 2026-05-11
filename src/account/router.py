from __future__ import annotations

from fastapi import APIRouter, Depends, status
from sqlmodel import Session

from src.account.schemas import AccountCreate, AccountRead
from src.account.service import create_account_for_user, get_user_accounts
from src.auth.dependencies import get_current_user
from src.common.database import get_db_session
from src.user.models import User

router = APIRouter(tags=["Accounts"])


@router.post("/account", response_model=AccountRead, status_code=status.HTTP_201_CREATED)
def create_account(
    payload: AccountCreate,
    session: Session = Depends(get_db_session),
    current_user: User = Depends(get_current_user),
) -> AccountRead:
    account = create_account_for_user(session=session, user_id=current_user.id, payload=payload)
    return AccountRead.model_validate(account)


@router.get("/accounts", response_model=list[AccountRead])
def list_accounts(
    session: Session = Depends(get_db_session),
    current_user: User = Depends(get_current_user),
) -> list[AccountRead]:
    accounts = get_user_accounts(session=session, user_id=current_user.id)
    return [AccountRead.model_validate(account) for account in accounts]

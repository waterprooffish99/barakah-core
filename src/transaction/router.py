from __future__ import annotations

from fastapi import APIRouter, Depends, HTTPException, status
from sqlmodel import Session

from src.auth.dependencies import get_current_user
from src.common.database import get_db_session
from src.common.exceptions import LedgerImbalanceError, ShariahViolationError
from src.transaction.schemas import TransactionCreate, TransactionRead
from src.transaction.service import TransactionOwnershipError, process_transfer
from src.user.models import User

router = APIRouter(tags=["Transactions"])


@router.post("/transfer", response_model=TransactionRead, status_code=status.HTTP_201_CREATED)
def transfer(
    payload: TransactionCreate,
    session: Session = Depends(get_db_session),
    current_user: User = Depends(get_current_user),
) -> TransactionRead:
    try:
        tx = process_transfer(session=session, actor_user_id=current_user.id, payload=payload)
        return TransactionRead.model_validate(tx)
    except ShariahViolationError as exc:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail=f"Shariah compliance failure: {exc}",
        ) from exc
    except (LedgerImbalanceError, ValueError, TransactionOwnershipError) as exc:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(exc),
        ) from exc

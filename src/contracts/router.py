from __future__ import annotations

from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException, status
from sqlmodel import Session

from src.auth.dependencies import get_current_user
from src.common.database import get_db_session
from src.contracts.schemas import ContractCreate, ContractRead
from src.contracts.service import (
    ContractNotFoundError,
    InvalidContractTransitionError,
    create_draft_murabaha,
    execute_murabaha,
)
from src.user.models import User

router = APIRouter(tags=["Contracts"])


@router.post("/murabaha", response_model=ContractRead, status_code=status.HTTP_201_CREATED)
def create_murabaha(
    payload: ContractCreate,
    session: Session = Depends(get_db_session),
    current_user: User = Depends(get_current_user),
) -> ContractRead:
    contract = create_draft_murabaha(session=session, user_id=current_user.id, payload=payload)
    return ContractRead.model_validate(contract)


@router.post("/murabaha/{contract_id}/execute", response_model=ContractRead)
def execute_murabaha_route(
    contract_id: UUID,
    session: Session = Depends(get_db_session),
    current_user: User = Depends(get_current_user),
) -> ContractRead:
    try:
        contract = execute_murabaha(session=session, user_id=current_user.id, contract_id=contract_id)
        return ContractRead.model_validate(contract)
    except ContractNotFoundError as exc:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(exc)) from exc
    except InvalidContractTransitionError as exc:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(exc)) from exc

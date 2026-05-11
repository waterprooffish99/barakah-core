from __future__ import annotations

from decimal import Decimal
from uuid import UUID

from sqlmodel import Session, select

from src.contracts.models import Contract, ContractStatus, ContractType
from src.contracts.schemas import ContractCreate


class ContractNotFoundError(ValueError):
    """Raised when the contract is not found for the given user."""


class InvalidContractTransitionError(ValueError):
    """Raised when a contract state transition is invalid."""


def create_draft_murabaha(*, session: Session, user_id: UUID, payload: ContractCreate) -> Contract:
    # Strict cost-plus rule: backend computes selling price; clients cannot provide it.
    selling_price: Decimal = payload.cost_price + payload.profit_margin

    contract = Contract(
        user_id=user_id,
        type=ContractType.MURABAHA,
        asset_description=payload.asset_description,
        cost_price=payload.cost_price,
        profit_margin=payload.profit_margin,
        selling_price=selling_price,
        status=ContractStatus.DRAFT,
    )
    session.add(contract)
    session.commit()
    session.refresh(contract)
    return contract


def execute_murabaha(*, session: Session, user_id: UUID, contract_id: UUID) -> Contract:
    contract = session.exec(
        select(Contract).where(Contract.id == contract_id, Contract.user_id == user_id)
    ).first()

    if contract is None:
        raise ContractNotFoundError("Contract not found")

    if contract.status != ContractStatus.DRAFT:
        raise InvalidContractTransitionError("Only DRAFT contracts can be executed")

    contract.status = ContractStatus.ACTIVE
    session.add(contract)
    session.commit()
    session.refresh(contract)
    return contract

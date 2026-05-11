from __future__ import annotations

from fastapi import APIRouter, Depends, HTTPException, status
from pydantic import BaseModel, ConfigDict, Field
from sqlmodel import Session, select

from src.auth.dependencies import get_current_user
from src.auth.utils import create_access_token, hash_password, verify_password
from src.common.database import get_db_session
from src.user.models import User
from src.user.schemas import UserCreate, UserRead

router = APIRouter(prefix="/auth", tags=["Auth"])


class LoginRequest(BaseModel):
    model_config = ConfigDict(extra="forbid")

    cnic: str = Field(min_length=5, max_length=32)
    password: str = Field(min_length=8, max_length=128)


class TokenResponse(BaseModel):
    model_config = ConfigDict(extra="forbid")

    access_token: str
    token_type: str = "bearer"


@router.post("/signup", response_model=UserRead, status_code=status.HTTP_201_CREATED)
def signup(payload: UserCreate, session: Session = Depends(get_db_session)) -> UserRead:
    existing_user = session.exec(select(User).where(User.cnic == payload.cnic)).first()
    if existing_user is not None:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="CNIC already registered",
        )

    user = User(
        name=payload.name,
        cnic=payload.cnic,
        hashed_password=hash_password(payload.password),
        risk_level=payload.risk_level,
        kyc_status=payload.kyc_status,
    )
    session.add(user)
    session.commit()
    session.refresh(user)
    return UserRead.model_validate(user)


@router.post("/login", response_model=TokenResponse)
def login(payload: LoginRequest, session: Session = Depends(get_db_session)) -> TokenResponse:
    user = session.exec(select(User).where(User.cnic == payload.cnic)).first()
    if user is None or not verify_password(payload.password, user.hashed_password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid credentials",
        )

    token = create_access_token(subject=user.id)
    return TokenResponse(access_token=token)


@router.get("/me", response_model=UserRead)
def me(current_user: User = Depends(get_current_user)) -> UserRead:
    return UserRead.model_validate(current_user)

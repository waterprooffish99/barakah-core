from __future__ import annotations

from fastapi import APIRouter, Depends
from sqlmodel import Session

from src.ai.schemas import AnomalyReport
from src.ai.service import analyze_user_transactions
from src.auth.dependencies import get_current_user
from src.common.database import get_db_session
from src.user.models import User

router = APIRouter(tags=["AI"])


@router.get("/ai/insights", response_model=AnomalyReport)
def ai_insights(
    session: Session = Depends(get_db_session),
    current_user: User = Depends(get_current_user),
) -> AnomalyReport:
    return analyze_user_transactions(session=session, user_id=current_user.id)

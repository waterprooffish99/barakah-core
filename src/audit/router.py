from __future__ import annotations

from fastapi import APIRouter, Depends
from sqlmodel import Session, select

from src.audit.models import AuditLog
from src.audit.schemas import AuditLogRead
from src.auth.dependencies import get_current_user
from src.common.database import get_db_session
from src.user.models import User

router = APIRouter(tags=["Audit"])


@router.get("/audit/logs", response_model=list[AuditLogRead])
def list_audit_logs(
    session: Session = Depends(get_db_session),
    current_user: User = Depends(get_current_user),
) -> list[AuditLogRead]:
    logs = session.exec(select(AuditLog).order_by(AuditLog.timestamp.desc())).all()
    return [AuditLogRead.model_validate(log) for log in logs]

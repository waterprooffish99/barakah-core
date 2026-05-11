from __future__ import annotations

from uuid import UUID

from sqlmodel import Session

from src.audit.models import AuditLog


def record_audit_log(
    *,
    session: Session,
    user_id: UUID | None,
    action: str,
    status_code: int,
    entity_id: UUID | None = None,
) -> None:
    audit_log = AuditLog(
        user_id=user_id,
        action=action,
        entity_id=entity_id,
        status_code=status_code,
    )
    session.add(audit_log)
    session.commit()

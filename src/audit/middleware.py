from __future__ import annotations

from uuid import UUID

from fastapi import Request
from sqlmodel import Session

from src.audit.service import record_audit_log
from src.auth.utils import TokenValidationError, decode_access_token
from src.common.database import engine

MUTATION_METHODS = {"POST", "PUT", "PATCH", "DELETE"}


def _extract_user_id_from_request(request: Request) -> UUID | None:
    auth_header = request.headers.get("authorization")
    if not auth_header:
        return None

    parts = auth_header.split(" ", 1)
    if len(parts) != 2 or parts[0].lower() != "bearer":
        return None

    token = parts[1].strip()
    if not token:
        return None

    try:
        claims = decode_access_token(token)
        return UUID(str(claims["sub"]))
    except (TokenValidationError, ValueError, KeyError):
        return None


async def audit_mutations_middleware(request: Request, call_next):
    if request.method not in MUTATION_METHODS:
        return await call_next(request)

    user_id = _extract_user_id_from_request(request)
    action = f"{request.method} {request.url.path}"

    try:
        response = await call_next(request)
        status_code = response.status_code
    except Exception:
        status_code = 500
        with Session(engine) as session:
            record_audit_log(session=session, user_id=user_id, action=action, status_code=status_code)
        raise

    with Session(engine) as session:
        record_audit_log(session=session, user_id=user_id, action=action, status_code=status_code)

    return response

from __future__ import annotations

import json
from uuid import UUID

import google.generativeai as genai
from sqlmodel import Session, select

from src.account.models import Account
from src.ai.schemas import AnomalyReport
from src.common.settings import settings
from src.transaction.models import Transaction

DEFAULT_REPORT = AnomalyReport(risk_score=0, flags=[], explanation="No anomalies detected (fallback mode).")


def _extract_json(text: str) -> dict:
    trimmed = text.strip()
    if trimmed.startswith("```"):
        lines = trimmed.splitlines()
        if len(lines) >= 3:
            trimmed = "\n".join(lines[1:-1]).strip()
    return json.loads(trimmed)


def analyze_user_transactions(*, session: Session, user_id: UUID) -> AnomalyReport:
    statement = (
        select(Transaction)
        .join(Account, Transaction.from_account == Account.id)
        .where(Account.user_id == user_id)
        .order_by(Transaction.id.desc())
        .limit(10)
    )
    transactions = list(session.exec(statement).all())

    if not settings.gemini_api_key:
        return DEFAULT_REPORT

    tx_lines = []
    for tx in transactions:
        tx_lines.append(
            (
                f"id={tx.id}; from={tx.from_account}; to={tx.to_account}; amount={tx.amount}; "
                f"mcc={tx.merchant_category_code}; shariah_cleared={tx.shariah_cleared}"
            )
        )

    if not tx_lines:
        tx_lines.append("No recent transactions.")

    prompt = (
        "You are a Shariah-compliant financial risk analyst. Analyze the following recent transactions "
        "for suspicious activity like rapid velocity or structuring. Return strictly valid JSON with this exact "
        "shape: {\"risk_score\": <int 0-100>, \"flags\": <array of strings>, \"explanation\": <string>} "
        "No markdown, no code fences, no extra keys.\n\nTransactions:\n"
        + "\n".join(tx_lines)
    )

    try:
        genai.configure(api_key=settings.gemini_api_key)
        model = genai.GenerativeModel("gemini-1.5-flash")
        response = model.generate_content(prompt)
        payload = _extract_json(response.text)
        return AnomalyReport.model_validate(payload)
    except Exception:
        return DEFAULT_REPORT

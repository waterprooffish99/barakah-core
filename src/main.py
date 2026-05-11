from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from src.account.router import router as account_router
from src.ai.router import router as ai_router
from src.audit.middleware import audit_mutations_middleware
from src.audit.router import router as audit_router
from src.auth.router import router as auth_router
from src.common.database import init_db
from src.common.settings import settings
from src.contracts.router import router as contracts_router
from src.transaction.router import router as transaction_router
from src.zakat.router import router as zakat_router

app = FastAPI(
    title="BarakahCore API",
    version="1.0.0",
    description=(
        "BarakahCore API is a Shariah-compliant financial platform with secure auth, "
        "Amanah/Mudarabah account management, immutable double-entry ledger posting, "
        "pre-execution compliance screening, Murabaha contract lifecycle support, "
        "Zakat hawl readiness tracking, universal audit logging, and AI-powered anomaly insights."
    ),
)

origins = ["*"]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth_router)
app.include_router(account_router)
app.include_router(ai_router)
app.include_router(transaction_router)
app.include_router(contracts_router)
app.include_router(zakat_router)
app.include_router(audit_router)
app.middleware("http")(audit_mutations_middleware)


@app.on_event("startup")
def startup() -> None:
    init_db()


@app.get("/health", tags=["system"])
def health() -> dict[str, str]:
    return {"status": "ok", "environment": settings.app_env}

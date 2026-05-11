# BarakahCore

Cloud-native, Shariah-compliant financial core for secure Islamic fintech workflows. BarakahCore is designed as a modular monolith today, with strict boundaries that support a future microservices split.

## Project Vision

BarakahCore provides a production-minded backend foundation for Islamic finance: zero-trust authentication, immutable accounting, Shariah gatekeeping, transparent Murabaha contracts, Zakat readiness, and explainable AI risk insights.

## Key Features

- Immutable double-entry ledger with debit/credit balance enforcement.
- Zero-Trust auth with JWT validation and protected routes.
- Murabaha contract engine with strict cost-plus logic and state transitions.
- Zakat Hawl tracking with lunar-year eligibility and liability calculation.
- Gemini-powered AI anomaly analysis with safe local fallback mode.

## Tech Stack

- FastAPI for API-first backend development.
- SQLModel + PostgreSQL for typed persistence and ACID storage.
- `uv` for dependency and environment management.
- Docker + Docker Compose for containerized deployment.

## Local Development Guide

1. Clone the repository:
```bash
git clone <your-repo-url>
cd barakah-core
```
2. Copy environment variables:
```bash
cp .env.example .env
```
3. (Optional) Update `.env` values, especially `DATABASE_URL`, `JWT_SECRET_KEY`, and `GEMINI_API_KEY`.
4. Sync dependencies with `uv`:
```bash
uv sync
```
5. Run the API locally:
```bash
uv run uvicorn src.main:app --host 0.0.0.0 --port 8000 --reload
```

## Docker Deployment Guide

Start the full stack (API + PostgreSQL):

```bash
docker compose up -d
```

Then check service health:

```bash
docker compose ps
```

## API Documentation

Once the server is running, interactive Swagger UI is available at:

- `http://localhost:8000/docs`

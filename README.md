# <div align="center">BarakahCore: Cloud-Native Islamic Financial Core</div>

<div align="center">

![Next.js](https://img.shields.io/badge/Next.js-000000?style=flat-square&logo=next.js&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-009688?style=flat-square&logo=fastapi&logoColor=white)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-4169E1?style=flat-square&logo=postgresql&logoColor=white)
![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white)
![Gemini AI](https://img.shields.io/badge/Gemini%20AI-4285F4?style=flat-square&logo=google&logoColor=white)
![License](https://img.shields.io/badge/License-Proprietary-blue?style=flat-square)
![Status](https://img.shields.io/badge/Status-MVP%20Ready-brightgreen?style=flat-square)

</div>

---

## The Vision

BarakahCore is a production-minded, cloud-native financial core engineered for the Islamic finance industry. Built on immutable double-entry accounting and zero-trust security principles, it delivers **Shariah-compliant transaction processing**, **automated Zakat liability tracking**, **Murabaha contract lifecycle management**, and **AI-powered risk anomaly detection** — all in a single, auditable platform.

> *"Barakah" (بَرَكَة) means blessing and increase. BarakahCore is designed to bring transparency, trust, and blessing to every financial transaction it powers.*

---

## Architecture Overview

BarakahCore follows a **Zero-Trust Backend + Modern UI** architecture:

```
┌─────────────────────────────────────────────────────────────┐
│                    BarakahCore Full Stack                    │
├──────────────────────────┬──────────────────────────────────┤
│   Frontend (Next.js)     │   Backend (FastAPI / Python)      │
│   TypeScript + Tailwind  │   SQLModel + Pydantic            │
│   Port: 3000             │   Port: 8001                     │
│   ─────────────────      │   ──────────────────             │
│   • Dashboard UI         │   • REST API                     │
│   • Contract Manager     │   • Murabaha Engine              │
│   • Analytics Views      │   • Zakat Calculator             │
│   • AI Insights Panel    │   • Shariah MCC Gatekeeper       │
│                          │   • Gemini AI Anomaly Detection  │
├──────────────────────────┴──────────────────────────────────┤
│              PostgreSQL (Port: 5433)                        │
│              ACID transactions, double-entry ledger          │
└─────────────────────────────────────────────────────────────┘
```

- **Zero-Trust Backend:** FastAPI/Python with JWT authentication, immutable ledger, and Shariah rule enforcement.
- **Modern UI:** Next.js with Tailwind CSS for responsive, developer-friendly interfaces.
- **AI Layer:** Google Gemini-powered anomaly detection with safe local fallback when no API key is configured.

---

## Key Features

### Murabaha Contract Engine
A strict cost-plus financing engine with full state lifecycle: `DRAFT` → `SUBMITTED` → `APPROVED` → `ACTIVE` → `SETTLED` or `CANCELLED`. Every contract enforces commodity purchase, margin disclosure, and Tamkeen liquidity requirements.

### Automated Zakat & Hawl Calculation
Lunar-year-based Zakat eligibility tracking with automatic Hawl (one-year holding period) computation per asset. Zakat liabilities are calculated and surfaced transparently — no black-box arithmetic.

### Shariah MCC Gatekeeper
A Merchant Category Code (MCC) filter that blocks transactions routed through prohibited industries (alcohol, gambling, pork, interest-based finance). Every blocked transaction is logged with reason for auditability.

### AI Risk Insights (Gemini)
Powered by Google Gemini, the AI layer performs anomaly detection on transaction patterns, identifies unusual volumes, flags suspicious counterparties, and provides natural-language risk summaries. Runs in safe local fallback mode when `GEMINI_API_KEY` is not set.

### Immutable Double-Entry Ledger
Every financial event is recorded as a balanced debit/credit entry. No amendments — only compensating entries. Full ACID guarantees via PostgreSQL.

### Zero-Trust Authentication
JWT-based auth with per-route protection. No implicit trust — every request is validated, logged, and scoped to its permissions.

---

## Quick Start Guide

BarakahCore requires **two terminal sessions** to run the full stack.

### Terminal 1 — Start the Database
```bash
# Navigate to the project root
cd barakah-core

# Copy environment variables
cp .env.example .env
# Edit .env and set: DATABASE_URL, JWT_SECRET_KEY, GEMINI_API_KEY (optional)

# Start PostgreSQL via Docker
docker compose up -d db

# Verify the database is healthy
docker compose ps
```

### Terminal 2 — Start the Backend API
```bash
# With dependencies already synced (first run: uv sync)
uv run uvicorn src.main:app --host 0.0.0.0 --port 8001 --reload

# The API will be available at http://localhost:8001
# Interactive Swagger docs at: http://localhost:8001/docs
```

### Terminal 3 — Start the Frontend
```bash
cd frontend
npm install
npm run dev

# The UI will be available at http://localhost:3000
```

---

## API Documentation

Once the backend is running, interactive API documentation is available:

| Tool | URL |
|------|-----|
| Swagger UI | `http://localhost:8001/docs` |
| ReDoc | `http://localhost:8001/redoc` |
| OpenAPI Schema | `http://localhost:8001/openapi.json` |

---

## Project Structure

```
barakah-core/
├── src/
│   ├── main.py              # FastAPI application entry point
│   ├── ai/                  # Gemini AI service & anomaly detection
│   ├── common/              # Shared settings, utilities, middleware
│   ├── contracts/           # Murabaha contract engine (router + service)
│   ├── transaction/         # Transaction ledger (models, schemas, service, router)
│   └── database.py          # SQLModel database configuration
├── frontend/                # Next.js + Tailwind CSS application
├── docker-compose.yml       # PostgreSQL + app container definitions
├── pyproject.toml           # Python dependencies (uv)
└── .env.example             # Environment variable template
```

---

## Tech Stack

| Layer | Technology | Purpose |
|-------|------------|---------|
| Backend | FastAPI + Python | Async REST API, typed with Pydantic |
| Database | PostgreSQL + SQLModel | ACID persistence, type-safe ORM |
| AI | Google Gemini | Anomaly detection, risk insights |
| Frontend | Next.js + TypeScript | Modern reactive UI |
| Styling | Tailwind CSS | Utility-first responsive design |
| Tooling | `uv` | Fast Python package manager |
| Containerization | Docker + Docker Compose | One-command deployment |

---

## License

Proprietary — All rights reserved. For licensing inquiries, contact the BarakahCore team.
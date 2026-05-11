# Quickstart: BarakahCore Foundation

## Prerequisites
- Python 3.12+
- Docker & Docker Compose
- uv package manager

## Setup
1. Clone the repository
2. Install dependencies: `uv sync`
3. Start Infrastructure: `docker-compose up -d` (PostgreSQL)
4. Run Migrations: `uv run alembic upgrade head`
5. Start API: `uv run fastapi dev src/main.py`

## Testing
Run tests with: `uv run pytest`

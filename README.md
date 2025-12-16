# URL Shortener

This is a URL shortener service built with FastAPI, SQLAlchemy, and SQLite.

## Development

### Prerequisites

-   Python 3.11+
-   uv

### Setup

```bash
uv sync
```

### Running

```bash
uv run uvicorn app.main:app --reload
```

# URL Shortener

This is a URL shortener service built with FastAPI, SQLAlchemy, and SQLite.

## Development

### Prerequisites

-   Python 3.11+
-   uv

### Setup

```bash
uv sync
```

### Running

```bash
uv run uvicorn app.main:app --reload
```

## Environment Variables

Copy `.env.example` to `.env` and adjust as needed:

-   `DATABASE_URL`: Connection string for the database (default: `sqlite+aiosqlite:///./app.db`)
-   `BASE_URL`: Base URL for short links (default: `http://localhost:8000`)
-   `DEFAULT_TTL_DAYS`: Default expiration time in days (default: `7`)

## Database Migrations

Initialize the database:

```bash
uv run alembic upgrade head
```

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

## Docker

Run the application with Docker Compose:

```bash
docker-compose up -d --build
```

The data will be persisted in the `./data` directory.

## Design Decisions

-   **FastAPI**: Modern, fast, and easy to use.
-   **SQLAlchemy + aiosqlite**: Async ORM for non-blocking I/O with SQLite.
-   **Base62 Encoding**: Short and deterministic IDs (e.g. `123` -> `1Z`).
-   **Pydantic**: Robust data validation.
-   **uv**: Super fast Python package manager.

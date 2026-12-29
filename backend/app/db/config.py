"""Database configuration loaded from the backend environment."""

import os
from pathlib import Path

from dotenv import load_dotenv
from sqlalchemy.engine import URL, make_url


BACKEND_DIR = Path(__file__).resolve().parents[2]
PRIMARY_ENV = BACKEND_DIR / ".env"
LEGACY_ENV = BACKEND_DIR / "backend" / ".env"
if PRIMARY_ENV.is_file():
    load_dotenv(PRIMARY_ENV, override=False)
elif LEGACY_ENV.is_file():
    load_dotenv(LEGACY_ENV, override=False)


class DatabaseConfigurationError(RuntimeError):
    """Raised when database credentials are not configured."""


def get_database_url() -> URL:
    direct_url = os.getenv("DATABASE_URL", "").strip()
    if direct_url:
        url = make_url(direct_url)
        if url.drivername in {"postgres", "postgresql"}:
            return url.set(drivername="postgresql+psycopg")
        return url

    required = {
        "DB_HOST": os.getenv("DB_HOST", "127.0.0.1"),
        "DB_PORT": os.getenv("DB_PORT", "5432"),
        "DB_NAME": os.getenv("DB_NAME", "wew_kendra"),
        "DB_USER": os.getenv("DB_USER", ""),
        "DB_PASSWORD": os.getenv("DB_PASSWORD", ""),
    }
    if not required["DB_USER"] and not required["DB_PASSWORD"]:
        return URL.create(
            drivername="sqlite+pysqlite",
            database=str(BACKEND_DIR / "wew_kendra.sqlite3"),
        )
    if not required["DB_USER"] or not required["DB_PASSWORD"]:
        raise DatabaseConfigurationError(
            "Database credentials are not configured. Set DATABASE_URL or DB_USER and DB_PASSWORD in backend/.env."
        )
    return URL.create(
        drivername="postgresql+psycopg",
        username=required["DB_USER"],
        password=required["DB_PASSWORD"],
        host=required["DB_HOST"],
        port=int(required["DB_PORT"]),
        database=required["DB_NAME"],
    )

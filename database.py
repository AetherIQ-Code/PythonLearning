import os
from sqlalchemy import create_engine, text
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

try:
    # Optional: load variables from a .env file if present
    from dotenv import load_dotenv  # type: ignore
    load_dotenv()
except Exception:
    # If python-dotenv isn't installed, we simply rely on existing env vars
    pass


def get_database_url() -> str:
    """Resolve the SQLAlchemy database URL from environment variables.

    Priority:
    1. DB_URL full DSN (e.g., postgresql+psycopg://user:pass@host:5432/db)
    2. Compose from DB_USER, DB_PASSWORD, DB_HOST, DB_PORT, DB_NAME

    Raises:
        RuntimeError: if configuration is missing.
    """
    db_url = os.getenv("DB_URL")
    if db_url:
        return db_url

    host = os.getenv("DB_HOST")
    port = os.getenv("DB_PORT", "5432")
    name = os.getenv("DB_NAME")
    user = os.getenv("DB_USER")
    password = os.getenv("DB_PASSWORD")

    if all([host, name, user, password]):
        return f"postgresql+psycopg://{user}:{password}@{host}:{port}/{name}"

    raise RuntimeError(
        "Database configuration missing. Set DB_URL or DB_USER/DB_PASSWORD/DB_HOST/DB_PORT/DB_NAME."
    )


SQLALCHEMY_DATABASE_URL = get_database_url()

# For PostgreSQL, no SQLite-specific connect args are needed
engine = create_engine(SQLALCHEMY_DATABASE_URL, pool_pre_ping=True)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()


def test_connection() -> bool:
    """Attempt a lightweight connection test to verify DB reachability."""
    try:
        with engine.connect() as conn:
            conn.execute(text("SELECT 1"))
        return True
    except Exception:
        return False

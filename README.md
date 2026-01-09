# FastAPI CRUD Project

This is a Python API server using FastAPI, SQLAlchemy, and Pydantic.
It supports CRUD operations and database integration.

## Setup

1.  Install dependencies:
    ```bash
    pip install -r requirements.txt
    ```

2.  Configure PostgreSQL connection:
        - Provide a full DSN via `DB_URL` (recommended), e.g.
            `postgresql+psycopg://postgres:password@localhost:5432/mydb`
        - Or set individual variables:
            - `DB_HOST`, `DB_PORT` (default 5432), `DB_NAME`, `DB_USER`, `DB_PASSWORD`
        - You can copy `.env.example` to `.env` and fill in your values.

3.  Run the server:
    ```bash
    uvicorn main:app --reload
    ```

### Notes
- Uses SQLAlchemy with the `psycopg` driver for PostgreSQL.
- If env vars are missing, the app will raise an error at startup.

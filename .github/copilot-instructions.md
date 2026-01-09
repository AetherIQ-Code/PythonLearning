# Agent Instructions

This project is a FastAPI server with CRUD operations using SQLAlchemy.

## Architecture
- **Entry Point**: [main.py](main.py) defines the FastAPI app and dependency injection for the DB session.
- **Database**: [database.py](database.py) manages the connection (SQLite by default). [models.py](models.py) defines ORM models.
- **Data Transfer**: [schemas.py](schemas.py) defines Pydantic models for request/response validation.
- **Business Logic**: [crud.py](crud.py) contains functions for DB interaction.

## Conventions
- Use Session dependency in all path operations interacting with DB.
- Separate Schema (Pydantic) from Model (SQLAlchemy).
- Use orm_mode = True in Pydantic schemas to support ORM objects.

## Workflows
- **Run**: Use the task "Run Server" or uvicorn main:app --reload.
- **Dependencies**: Manage via requirements.txt.

# Grocery Management System

Grocery Management System full-stack web app for managing grocery store operations.
Project split into Next.js frontend and FastAPI backend.

## Project Structure

- `frontend/` - Client application (Next.js + React + TypeScript)
- `backend/` - API server (FastAPI + SQLAlchemy)

## Tech Stack

### Frontend

- Next.js `16.2.6`
- React `19.2.4`
- TypeScript `^5`
- Tailwind CSS `^4`
- ESLint `^9`

### Backend

- FastAPI
- Uvicorn
- SQLAlchemy
- PostgreSQL driver: `psycopg2-binary`
- Alembic
- python-jose
- passlib with bcrypt
- pydantic[email]
- python-dotenv

## Quick Start

### 1) Backend

```bash
cd backend
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

Backend runs on `http://127.0.0.1:8000`.
Health/root endpoint: `GET /` returns `{"message": "API is working!"}`.

### 2) Frontend

```bash
cd frontend
npm install
npm run dev
```

Frontend runs on `http://localhost:3000`.

## Goal

Build clean, scalable grocery management platform with modern web stack and separated frontend/backend architecture.



## Status
In Development
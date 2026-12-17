# Advisory Desk

A client-facing legal information app. Clients log in, browse and contact
advocates, read case-type information and hearing rules, and ask doubts to
an FAQ assistant built with RAG.

## Features
- JWT authentication (register, login, protected routes)
- Advocate directory with search and filters (name, city, case type, experience)
- Advocate profile with direct email and phone contact
- Case-type information and hearing rules
- FAQ assistant: Chroma vector search + Gemini, answers shown with sources
- Pytest test suite (auth and protected content routes)

## Tech Stack
- Backend: Python, FastAPI, SQLAlchemy, PostgreSQL, Pydantic, JWT, Argon2
- AI: ChromaDB (vector search), Gemini API (RAG)
- Frontend: Next.js (App Router), TypeScript, Tailwind CSS
- Tools: Docker, Pytest, Git

## Architecture
Next.js client -> FastAPI routes -> auth dependency -> SQLAlchemy -> PostgreSQL

FAQ assistant: question -> Chroma search (top 3 chunks) -> Gemini -> answer + sources

## Project Structure
app/        FastAPI backend (api, core, Database, schemas, rag)
scripts/    seed.py (sample data), ingest.py (builds the knowledge base)
tests/      pytest tests
web/        Next.js frontend


## Run Locally

### Backend
1. python -m venv .venv and activate it
2. pip install -r requirements.txt
3. Copy .env.example to .env and fill in the values
4. python -m scripts.seed
5. python -m scripts.ingest
6. uvicorn app.main:app --reload

API docs: http://127.0.0.1:8000/docs

### Frontend
1. cd web
2. Create web/.env.local with NEXT_PUBLIC_API_URL=http://127.0.0.1:8000
3. npm install
4. npm run dev

App: http://localhost:3000

### Docker (backend + Postgres)
docker compose up --build

## Tests
python -m pytest -q

## API Overview
| Method | Path | Auth |
|---|---|---|
| POST | /auth/register | No |
| POST | /auth/login | No |
| GET | /auth/me | Yes |
| GET | /advocates | Yes |
| GET | /advocates/{id} | Yes |
| GET | /case-types, /case-types/{id} | Yes |
| GET | /hearing-rules | Yes |
| POST | /chat | Yes |

## Notes
- Advocate names, contacts and all case/rule text in the seed data are
  samples for demo purposes only.
- General information only, not legal advice.
- Possible improvements: Google OAuth, httpOnly cookie auth, Alembic
  migrations, admin panel for content, Hindi chatbot support.

## Live Demo
Coming soon
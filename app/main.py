from app.core.config import Settings
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi import Depends, FastAPI
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy import text
from sqlalchemy.orm import Session
from app.Database import models  # noqa: F401
from app.Database.session import Base, engine, get_db
from app.api import advocate, auth, content
from app.api import advocate, auth, chat, content


Base.metadata.create_all(bind=engine)

app = FastAPI(title="Advisory Desk")

app.add_middleware(
    CORSMiddleware,
    allow_origins=Settings.ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth.router)
app.include_router(advocate.router)
app.include_router(content.router)
app.include_router(chat.router)


@app.get("/health")
def health(Database : Session = Depends(get_db)):
    Database.execute(text("SELECT 1"))
    return {"status": "ok", "db": "connected"}  
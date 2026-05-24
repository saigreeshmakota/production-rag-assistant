from fastapi import FastAPI

from app.core.database import (
    Base,
    engine
)

from app.models.user import User
from app.models.chat import ChatMessage

from app.api.routes.auth import (
    router as auth_router
)

from app.api.routes.document import (
    router as document_router
)

from app.api.routes.chat import (
    router as chat_router
)

# ---------------- CREATE DATABASE TABLES ---------------- #

Base.metadata.create_all(
    bind=engine
)

# ---------------- FASTAPI APP ---------------- #

app = FastAPI(
    title="Production Grade RAG Assistant"
)

# ---------------- ROUTERS ---------------- #

app.include_router(auth_router)

app.include_router(document_router)

app.include_router(chat_router)

# ---------------- ROOT ---------------- #

@app.get("/")
async def root():

    return {
        "message": "RAG Assistant API Running"
    }
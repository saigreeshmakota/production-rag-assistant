from fastapi import FastAPI
from slowapi import Limiter, _rate_limit_exceeded_handler
from slowapi.errors import RateLimitExceeded
from slowapi.middleware import SlowAPIMiddleware
from slowapi.util import get_remote_address

from app.core.database import Base, engine
from app.models.user import User
from app.models.chat import ChatMessage
from app.api.routes.auth import router as auth_router
from app.api.routes.document import router as document_router
from app.api.routes.chat import router as chat_router

Base.metadata.create_all(bind=engine)

limiter = Limiter(key_func=get_remote_address, default_limits=["120/minute"])

app = FastAPI(
    title="Production Grade RAG Assistant",
    version="1.1.0",
    description="Multi-user PDF question answering with retrieval-augmented generation.",
)
app.state.limiter = limiter
app.add_exception_handler(RateLimitExceeded, _rate_limit_exceeded_handler)
app.add_middleware(SlowAPIMiddleware)

app.include_router(auth_router)
app.include_router(document_router)
app.include_router(chat_router)


@app.get("/")
async def root():
    return {"message": "RAG Assistant API Running", "version": app.version}

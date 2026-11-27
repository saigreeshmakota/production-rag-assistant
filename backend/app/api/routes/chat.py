from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel, Field

from app.core.security import get_current_user
from app.services.rag_service import retrieve_relevant_chunks
from app.services.llm_service import generate_response
from app.services.memory_service import save_message, get_chat_history

router = APIRouter(prefix="/chat", tags=["Chat"])


class ChatRequest(BaseModel):
    query: str = Field(min_length=1, max_length=4000)
    session_id: str = Field(min_length=1, max_length=128)


@router.post("/")
async def chat(
    request: ChatRequest,
    current_user: dict = Depends(get_current_user),
):
    user_email = current_user["email"]
    history = get_chat_history(request.session_id, user_email)

    retrieval = retrieve_relevant_chunks(request.query, user_email)
    chunks = retrieval["documents"]
    sources = retrieval["sources"]

    response = generate_response(request.query, chunks, history)

    save_message(request.session_id, "user", request.query, user_email)
    save_message(request.session_id, "assistant", response, user_email)

    return {"answer": response, "sources": sources}

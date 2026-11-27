from fastapi import APIRouter, Depends, Query

from app.core.security import get_current_user
from app.services.rag_service import retrieve_relevant_chunks
from app.services.llm_service import generate_response
from app.services.memory_service import save_message, get_chat_history

router = APIRouter(prefix="/chat", tags=["Chat"])


@router.post("/")
async def chat(
    query: str = Query(min_length=1, max_length=4000),
    session_id: str = Query(min_length=1, max_length=128),
    current_user: dict = Depends(get_current_user),
):
    # Keep compatibility with the existing Streamlit frontend, which sends
    # query and session_id as URL parameters.
    user_email = current_user["email"]
    history = get_chat_history(session_id, user_email)

    retrieval = retrieve_relevant_chunks(query, user_email)
    response = generate_response(query, retrieval["documents"], history)

    save_message(session_id, "user", query, user_email)
    save_message(session_id, "assistant", response, user_email)

    return {"answer": response, "sources": retrieval["sources"]}

from fastapi import (
    APIRouter,
    Depends
)

from app.core.security import (
    get_current_user
)

from app.services.rag_service import (
    retrieve_relevant_chunks
)

from app.services.llm_service import (
    generate_response
)

from app.services.memory_service import (
    save_message,
    get_chat_history
)

router = APIRouter(
    prefix="/chat",
    tags=["Chat"]
)

@router.post("/")
async def chat(
    query: str,
    session_id: str,
    current_user = Depends(get_current_user)
):

    print("\n===== CURRENT USER =====")

    print(current_user)

    history = get_chat_history(
        session_id
    )

    save_message(
        session_id,
        "user",
        query
    )

    retrieval = retrieve_relevant_chunks(
        query,
        current_user["email"]
    )

    chunks = retrieval["documents"]

    print("\n===== RETRIEVAL RESULT =====")

    print(retrieval)

    print("\n===== CHUNKS =====")

    print(chunks)

    sources = retrieval["sources"]

    response = generate_response(
        query,
        chunks,
        history
    )

    save_message(
        session_id,
        "assistant",
        response
    )

    return {
        "answer": response,
        "sources": sources
    }
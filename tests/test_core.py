from app.utils.chunking import chunk_text, CHUNK_SIZE, CHUNK_OVERLAP
from app.services.memory_service import save_message, get_chat_history, chat_memory


def test_empty_text_returns_no_chunks():
    assert chunk_text("   ") == []


def test_text_is_chunked_with_configured_size():
    text = "x" * (CHUNK_SIZE * 2 + 100)
    chunks = chunk_text(text)
    assert len(chunks) >= 2
    assert all(len(chunk) <= CHUNK_SIZE for chunk in chunks)


def test_chunk_overlap_is_configured():
    assert CHUNK_OVERLAP > 0
    assert CHUNK_OVERLAP < CHUNK_SIZE


def test_memory_is_isolated_between_users():
    session = "shared-session-for-test"
    save_message(session, "user", "alice question", "alice@example.com")
    save_message(session, "user", "bob question", "bob@example.com")
    assert get_chat_history(session, "alice@example.com")[0]["content"] == "alice question"
    assert get_chat_history(session, "bob@example.com")[0]["content"] == "bob question"


def test_memory_is_bounded():
    session = "bounded-session-for-test"
    for index in range(20):
        save_message(session, "user", str(index), "bounded@example.com")
    history = get_chat_history(session, "bounded@example.com")
    assert len(history) <= 12
    assert history[-1]["content"] == "19"

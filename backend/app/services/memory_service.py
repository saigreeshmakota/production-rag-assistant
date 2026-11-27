from collections import defaultdict

# In-process memory is suitable for this single-instance demo only.
# Use Redis or a persistent conversation table for multi-worker deployments.
chat_memory = defaultdict(list)
MAX_HISTORY_MESSAGES = 12
MAX_MESSAGE_CHARS = 4000


def save_message(session_id: str, role: str, content: str, user_email: str) -> None:
    key = (user_email, session_id)
    chat_memory[key].append({
        "role": role,
        "content": content[:MAX_MESSAGE_CHARS],
    })
    chat_memory[key] = chat_memory[key][-MAX_HISTORY_MESSAGES:]


def get_chat_history(session_id: str, user_email: str) -> list[dict]:
    return list(chat_memory.get((user_email, session_id), []))

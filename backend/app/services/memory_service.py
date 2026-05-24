chat_memory = {}

def save_message(session_id, role, content):

    if session_id not in chat_memory:
        chat_memory[session_id] = []

    chat_memory[session_id].append({
        "role": role,
        "content": content
    })

def get_chat_history(session_id):

    return chat_memory.get(session_id, [])
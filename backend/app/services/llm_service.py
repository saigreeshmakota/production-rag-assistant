from openai import OpenAI

client = OpenAI()

# ---------------- GENERATE RESPONSE ---------------- #

def generate_response(
    query,
    context_chunks,
    history
):

    context = "\n\n".join(
        context_chunks
    )

    history_text = ""

    for msg in history:

        history_text += (
            f"{msg['role']}: "
            f"{msg['content']}\n"
        )

    prompt = f"""
You are a helpful AI assistant.

Answer ONLY using the provided document context.

If the answer is not present in the context,
say:
"The information is not available in the uploaded documents."

--------------------------------------------------

Conversation History:
{history_text}

--------------------------------------------------

Document Context:
{context}

--------------------------------------------------

User Question:
{query}

--------------------------------------------------

Provide a detailed and helpful answer
based ONLY on the document context.
"""

    response = client.chat.completions.create(

        model="gpt-3.5-turbo",

        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],

        max_tokens=500,

        temperature=0.7
    )

    return response.choices[0].message.content


# ---------------- STREAM RESPONSE ---------------- #

def stream_response(
    query,
    context_chunks,
    history
):

    context = "\n\n".join(
        context_chunks
    )

    history_text = ""

    for msg in history:

        history_text += (
            f"{msg['role']}: "
            f"{msg['content']}\n"
        )

    prompt = f"""
You are a helpful AI assistant.

Answer ONLY using the provided document context.

If the answer is not present in the context,
say:
"The information is not available in the uploaded documents."

--------------------------------------------------

Conversation History:
{history_text}

--------------------------------------------------

Document Context:
{context}

--------------------------------------------------

User Question:
{query}

--------------------------------------------------

Provide a detailed and helpful answer
based ONLY on the document context.
"""

    response = client.chat.completions.create(

        model="gpt-3.5-turbo",

        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],

        max_tokens=500,

        temperature=0.7,

        stream=True
    )

    full_response = ""

    for chunk in response:

        delta = chunk.choices[0].delta.content

        if delta:

            full_response += delta

            yield delta
import chromadb

from sentence_transformers import (
    SentenceTransformer
)

client = chromadb.PersistentClient(
    path="vectordb"
)

collection = client.get_or_create_collection(
    name="documents"
)

embedding_model = SentenceTransformer(
    "all-MiniLM-L6-v2"
)


def store_embeddings(
    chunks,
    filename,
    user_email
):

    for index, chunk in enumerate(chunks):

        embedding = embedding_model.encode(
            chunk
        ).tolist()

        collection.add(

            documents=[chunk],

            embeddings=[embedding],

            metadatas=[
                {
                    "source": filename,
                    "user": user_email
                }
            ],

            ids=[
                f"{filename}_{index}"
            ]
        )
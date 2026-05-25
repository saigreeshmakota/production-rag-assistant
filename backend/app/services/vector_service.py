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

            documents=[
                chunk
            ],

            embeddings=[
                embedding
            ],

            metadatas=[
                {
                    "source": filename,
                    "user": user_email
                }
            ],

            ids=[
                f"{user_email}_{filename}_{index}"
            ]
        )

def retrieve_documents(
    query,
    user_email,
    n_results=5
):

    query_embedding = embedding_model.encode(
        query
    ).tolist()

    results = collection.query(

        query_embeddings=[
            query_embedding
        ],

        n_results=n_results,

        where={
            "user": user_email
        }
    )

    documents = results["documents"][0]

    metadatas = results["metadatas"][0]

    sources = list(set(
        [
            meta["source"]
            for meta in metadatas
        ]
    ))

    return {
        "documents": documents,
        "sources": sources
    }        
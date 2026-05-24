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


def retrieve_relevant_chunks(
    query,
    user_email
):

    query_embedding = embedding_model.encode(
        query
    ).tolist()

    results = collection.query(

        query_embeddings=[query_embedding],

        n_results=5,

        where={
            "user": user_email
        }
    )

    documents = results["documents"][0]

    metadatas = results["metadatas"][0]

    sources = []

    for meta in metadatas:

        source = meta["source"]

        if source not in sources:

            sources.append(source)

    return {
        "documents": documents,
        "sources": sources
    }
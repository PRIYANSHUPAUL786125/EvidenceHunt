from langchain_chroma import Chroma
from app.services.embedding import embeddings_model

vector_store = Chroma(
    collection_name="evidencehunt_documents",
    embedding_function=embeddings_model,
    persist_directory="./chroma_db"
)


def store_chunks(chunks, document_id):
    """
    Store document chunks and their metadata in ChromaDB.
    """

    texts = [chunk["text"] for chunk in chunks]

    metadatas = [
        {
            "document_id": document_id,
            "chunk_id": chunk["chunk_id"],
            "page": chunk["page"]
        }
        for chunk in chunks
    ]

    ids = [chunk["chunk_id"] for chunk in chunks]

    vector_store.add_texts(
        texts=texts,
        metadatas=metadatas,
        ids=ids
    )

    return len(texts)


def search_chunks(question, document_id, k=4):
    results = vector_store.similarity_search(
        query=question,
        k=k,
        filter={"document_id": document_id}
    )

    return results

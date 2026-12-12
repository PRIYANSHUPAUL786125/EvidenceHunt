
from app.services.vector_store import store_chunks, search_chunks

chunks = [
    {
        "chunk_id": "test-1",
        "page": 1,
        "text": "Software engineering is the systematic approach to designing, developing and maintaining software."
    },
    {
        "chunk_id": "test-2",
        "page": 2,
        "text": "Machine learning enables computers to learn patterns from data."
    },
    {
        "chunk_id": "test-3",
        "page": 3,
        "text": "Software testing helps identify bugs and verify that an application meets its requirements."
    }
]

# Store chunks
count = store_chunks(chunks, document_id="test-document")

print(f"Stored {count} chunks successfully!")

# Search
question = "How do we find bugs in software?"

results = search_chunks(question, k=2)

print("\nSearch Results:")

for result in results:
    print("\nPage:", result.metadata["page"])
    print("Text:", result.page_content)

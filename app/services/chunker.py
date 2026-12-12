from uuid import uuid4
from langchain_text_splitters import RecursiveCharacterTextSplitter


def create_chunks(pages):
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=100,
        separators=["\n\n", "\n", " ", ""],
        length_function=len
    )

    chunks = []

    for page_data in pages:
        page_number = page_data["page"]
        text = page_data["text"].strip()

        if not text:
            continue

        page_chunks = splitter.split_text(text)

        for chunk_text in page_chunks:
            chunks.append({
                "chunk_id": str(uuid4()),
                "page": page_number,
                "text": chunk_text
            })

    return chunks


from fastapi import FastAPI, UploadFile, File, HTTPException
from uuid import uuid4
import pymupdf

from app.services.chunker import create_chunks
from app.services.vector_store import store_chunks

app = FastAPI(title="EvidenceHunt API")


@app.get("/")
def home():
    return {"message": "Welcome to EvidenceHunt"}


@app.post("/api/documents/upload")
async def upload_pdf(file: UploadFile = File(...)):

    if not file.filename.lower().endswith(".pdf"):
        raise HTTPException(
            status_code=400,
            detail="Only PDF files are allowed"
        )

    content = await file.read()

    try:
        document = pymupdf.open(
            stream=content,
            filetype="pdf"
        )

        pages = []

        for page_number, page in enumerate(document, start=1):
            pages.append({
                "page": page_number,
                "text": page.get_text("text")
            })

        document.close()

    except Exception:
        raise HTTPException(
            status_code=400,
            detail="Invalid or corrupted PDF"
        )

    # Step 1: Create chunks
    chunks = create_chunks(pages)

    if not chunks:
        raise HTTPException(
            status_code=400,
            detail="No extractable text found in PDF"
        )

    # Step 2: Generate a unique document ID
    document_id = str(uuid4())

    # Step 3: Store chunks and generate embeddings
    stored_count = store_chunks(
        chunks,
        document_id=document_id
    )

    return {
        "message": "PDF uploaded and indexed successfully",
        "document_id": document_id,
        "filename": file.filename,
        "total_pages": len(pages),
        "total_chunks": len(chunks),
        "stored_chunks": stored_count
    }

from app.api.routes.chat import router as chat_router

app.include_router(
    chat_router,
    prefix="/api/chat",
    tags=["Chat"]
)
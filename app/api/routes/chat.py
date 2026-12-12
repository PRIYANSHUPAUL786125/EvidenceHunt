
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from app.services.question_rewriter import rewrite_question

from app.services.vector_store import search_chunks
from app.services.answer_generator import generate_answer
from app.services.conversation import (
    create_conversation,
    get_conversation,
    add_message
)

router = APIRouter()


class ConversationRequest(BaseModel):
    document_id: str


class ChatRequest(BaseModel):
    conversation_id: str
    question: str


@router.post("/start")
def start_conversation(request: ConversationRequest):

    conversation_id = create_conversation(
        document_id=request.document_id
    )

    return {
        "conversation_id": conversation_id,
        "message": "Conversation started successfully"
    }



@router.post("/ask")
def ask_question(request: ChatRequest):

    conversation = get_conversation(request.conversation_id)

    if not conversation:
        raise HTTPException(
            status_code=404,
            detail="Conversation not found"
        )

    document_id = conversation["document_id"]
    history = conversation["messages"]

    # Step 1: Rewrite the follow-up question
    standalone_question = rewrite_question(
        question=request.question,
        history=history
    )

    # Step 2: Retrieve relevant document chunks
    results = search_chunks(
        question=standalone_question,
        document_id=document_id,
        k=4
    )

    if not results:
        raise HTTPException(
            status_code=404,
            detail="No relevant content found"
        )

    # Step 3: Generate the answer
    answer = generate_answer(
        question=standalone_question,
        retrieved_chunks=results,
        history=history
    )

    # Step 4: Save conversation messages
    add_message(
        request.conversation_id,
        "user",
        request.question
    )

    add_message(
        request.conversation_id,
        "assistant",
        answer
    )

    sources = [
        {
            "page": doc.metadata["page"],
            "text": doc.page_content
        }
        for doc in results
    ]

    return {
        "conversation_id": request.conversation_id,
        "question": request.question,
        "rewritten_question": standalone_question,
        "answer": answer,
        "sources": sources
    }

@router.get("/history/{conversation_id}")
def get_chat_history(conversation_id: str):

    conversation = get_conversation(conversation_id)

    if not conversation:
        raise HTTPException(
            status_code=404,
            detail="Conversation not found"
        )

    return {
        "conversation_id": conversation_id,
        "document_id": conversation["document_id"],
        "messages": conversation["messages"]
    }

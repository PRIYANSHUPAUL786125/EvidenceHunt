
import os
from pathlib import Path
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI

ENV_PATH = Path(__file__).resolve().parents[2] / ".env"
load_dotenv(ENV_PATH, override=True)

llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    google_api_key=os.getenv("GEMINI_API_KEY"),
    temperature=0
)



def generate_answer(question, retrieved_chunks,history=None):

    context = ""
    if history:
        for message in history[-6:]:
            context += (
                f"{message['role']}: {message['content']}\n"
            )
    for chunk in retrieved_chunks:
        page = chunk.metadata["page"]
        context += f"""
[Page {page}]
{chunk.page_content}
"""

    prompt = f"""
You are EvidenceHunt, a document question-answering assistant.

Answer the question using ONLY the provided context.

Rules:
1. Do not invent information.
2. If the context does not contain the answer, say so.
3. Cite claims using [Page X].
4. Keep the answer clear and structured.
5. Never cite a page that is not present in the context.

Context:
{context}

Question:
{question}
"""

    response = llm.invoke(prompt)

    if isinstance(response.content, str):
        return response.content

    return "\n".join(
        block["text"]
        for block in response.content
        if isinstance(block, dict) and block.get("type") == "text"
    )

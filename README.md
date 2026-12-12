
<div align="center">

# 🔎 EvidenceHunt

### AI-Powered Document Intelligence & Evidence-Based Question Answering

Upload documents. Ask questions. Get answers backed by evidence.

EvidenceHunt is an AI-powered PDF question-answering system built using Retrieval-Augmented Generation (RAG). It retrieves relevant document content and generates contextual answers with page-level source references.

<br/>

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-009688?style=for-the-badge&logo=fastapi&logoColor=white)
![LangChain](https://img.shields.io/badge/LangChain-1C3C3C?style=for-the-badge&logo=chainlink&logoColor=white)
![ChromaDB](https://img.shields.io/badge/ChromaDB-Vector%20Database-purple?style=for-the-badge)
![Gemini](https://img.shields.io/badge/Google%20Gemini-8E75B2?style=for-the-badge&logo=googlegemini&logoColor=white)

</div>

---

## ✨ What is EvidenceHunt?

Traditional document search often requires manually scanning pages to find relevant information.

EvidenceHunt simplifies this process by combining semantic search with generative AI.

Instead of searching for exact keywords, users can ask natural-language questions about an uploaded PDF and receive answers grounded in the document.

**The core idea:**

- Find relevant information, not just matching keywords.
- Understand follow-up questions using conversation context.
- Generate answers using retrieved document evidence.
- Identify the pages supporting the generated answer.

---

## 🚀 Features

| Feature | Description |
|---|---|
| 📄 PDF Processing | Extract text and page information using PyMuPDF. |
| ✂️ Intelligent Chunking | Split documents into overlapping chunks using LangChain. |
| 🧠 Semantic Search | Retrieve relevant content using Gemini embeddings. |
| 🗄️ Vector Storage | Store and search embeddings using ChromaDB. |
| 💬 AI Question Answering | Generate context-grounded answers using Gemini 2.5 Flash. |
| 🔗 Follow-up Questions | Rewrite contextual questions into standalone queries. |
| 📚 Source References | Return retrieved text chunks with their original page numbers. |
| ⚡ REST API | Expose functionality through FastAPI endpoints. |

---

## 🏗️ System Architecture

```mermaid
flowchart TD
    A["PDF Upload"] --> B["PyMuPDF Extraction"]
    B --> C["Text Chunking"]
    C --> D["Gemini Embeddings"]
    D --> E[("ChromaDB")]

    F["User Question"] --> G["Question Rewriter"]
    G --> H["Semantic Retrieval"]
    E --> H
    H --> I["Retrieved Document Chunks"]
    I --> J["Gemini 2.5 Flash"]
    J --> K["Answer + Page References"]
```

### How it works

**1. Document ingestion**

- User uploads a PDF.
- PyMuPDF extracts text page by page.
- LangChain splits extracted text into overlapping chunks.
- Each chunk retains its page number and document ID.

**2. Vector indexing**

- Gemini generates embeddings for document chunks.
- ChromaDB stores the vectors alongside metadata.
- Metadata enables document-specific retrieval and page references.

**3. Question answering**

- User submits a natural-language question.
- Gemini rewrites follow-up questions using conversation history.
- ChromaDB retrieves the most relevant chunks.
- Gemini generates an answer using the retrieved context.

**4. Evidence retrieval**

- Original page numbers are preserved as chunk metadata.
- The API returns source snippets alongside the generated answer.

---

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python | Backend development |
| FastAPI | REST API |
| PyMuPDF | PDF text extraction |
| LangChain | Text splitting and AI integration |
| Google Gemini Embeddings | Vector representations |
| Gemini 2.5 Flash | Answer generation and question rewriting |
| ChromaDB | Vector database |
| Pydantic | Request validation |

---

## 📁 Project Structure

```text
EvidenceHunt/
│
├── app/
│   ├── api/
│   │   └── routes/
│   │       ├── documents.py
│   │       └── chat.py
│   │
│   ├── services/
│   │   ├── pdf_parser.py
│   │   ├── chunker.py
│   │   ├── embedding.py
│   │   ├── vector_store.py
│   │   ├── answer_generator.py
│   │   ├── question_rewriter.py
│   │   └── conversation.py
│   │
│   ├── core/
│   └── main.py
│
├── chroma_db/
├── .env.example
├── .gitignore
├── requirements.txt
└── README.md
```

---

## ⚙️ Getting Started

### Prerequisites

- Python 3.10+
- Google Gemini API key

### 1. Clone the repository

```bash
git clone https://github.com/PRIYANSHUPAUL786125/EvidenceHunt.git

cd EvidenceHunt
```

### 2. Create a virtual environment

**Windows:**

```powershell
python -m venv venv
venv\Scripts\activate
```

**Linux / macOS:**

```bash
python -m venv venv
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file:

```env
GEMINI_API_KEY=your_gemini_api_key
```

### 5. Start the server

```bash
uvicorn app.main:app --reload
```

### 6. Explore the API

Open:

http://127.0.0.1:8000/docs

---

## 🔌 API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| POST | `/api/documents/upload` | Upload and index a PDF |
| POST | `/api/chat/start` | Start a document conversation |
| POST | `/api/chat/ask` | Ask a question about a document |
| GET | `/api/chat/history/{conversation_id}` | Retrieve conversation history |

### Example: Ask a question

**Request**

```json
{
  "conversation_id": "your-conversation-id",
  "question": "Explain the second type in more detail"
}
```

**Response (simplified)**

```json
{
  "question": "Explain the second type in more detail",
  "rewritten_question": "Explain the Process part of the 3 P's in software certification",
  "answer": "Process certification focuses on an organisation's development methods...",
  "sources": [
    {
      "page": 1,
      "text": "Organisation's development methods..."
    }
  ]
}
```

---


## 🔮 Future Improvements

- **Advanced Retrieval:** Improve retrieval accuracy using reranking, similarity thresholds, and duplicate chunk filtering.
- **Persistent Conversations:** Store chat history and document metadata in a database.
- **Interactive Frontend:** Build a React-based interface for PDF uploads and conversational Q&A.
- **Evidence Viewer:** Display relevant PDF pages and highlight source passages supporting generated answers.
- **Evaluation Pipeline:** Measure retrieval relevance, answer faithfulness, and citation accuracy.
- **Deployment:** Deploy the application with scalable backend and vector storage infrastructure.


## 🎯 Project Objective

EvidenceHunt explores how Retrieval-Augmented Generation can make information inside documents more accessible, searchable, and useful.

The goal is not just to generate answers, but to connect generated responses with the original document evidence.

---

<div align="center">

**Built with curiosity and a passion for AI engineering.**

⭐ If you find this project interesting, consider giving it a star!

</div>

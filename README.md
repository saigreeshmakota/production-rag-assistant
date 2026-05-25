Production Grade Multi-User RAG Assistant

A scalable Retrieval-Augmented Generation (RAG) based conversational AI assistant built using FastAPI, Streamlit, ChromaDB, OpenAI, SQLAlchemy, and SQLite.

This project enables users to:

Upload multiple PDF documents
Perform semantic search over uploaded documents
Ask conversational questions
Receive AI-generated responses grounded in document context
Maintain persistent chat history
Support multi-user authentication and document isolation
🚀 Features
🔐 Authentication System
User Registration
User Login
JWT Token Authentication
Secure Password Hashing using bcrypt
Multi-user support
📄 Document Management
Upload multiple PDF files
Extract text from PDFs
Chunk large documents
Generate embeddings using SentenceTransformers
Store embeddings in ChromaDB
User-specific document isolation
Delete uploaded documents
🤖 Conversational RAG Chat
ChatGPT-style conversational interface
Context-aware responses
Conversational memory
Semantic retrieval
Source citation support
Multi-document querying
🧠 AI & Retrieval Pipeline
SentenceTransformer embeddings
ChromaDB vector similarity search
OpenAI LLM integration
Relevant chunk retrieval
Context-grounded answer generation
💾 Persistent Storage
SQLite database using SQLAlchemy
Persistent user storage
Persistent chat history
Persistent authentication system
🛠 Tech Stack
Frontend
Streamlit
Backend
FastAPI
Database
SQLite
SQLAlchemy ORM
Vector Database
ChromaDB
Embedding Model
SentenceTransformers
all-MiniLM-L6-v2
LLM
OpenAI GPT
Authentication
JWT Tokens
Passlib bcrypt hashing
📁 Project Structure
production-rag-assistant/

├── backend/
│
│   ├── app/
│   │
│   │   ├── api/
│   │   │   └── routes/
│   │   │       ├── auth.py
│   │   │       ├── chat.py
│   │   │       └── document.py
│   │   │
│   │   ├── core/
│   │   │       ├── database.py
│   │   │       └── security.py
│   │   │
│   │   ├── models/
│   │   │       ├── user.py
│   │   │       └── chat.py
│   │   │
│   │   ├── schemas/
│   │   │       └── auth.py
│   │   │
│   │   ├── services/
│   │   │       ├── document_service.py
│   │   │       ├── llm_service.py
│   │   │       ├── memory_service.py
│   │   │       ├── rag_service.py
│   │   │       └── vector_service.py
│   │   │
│   │   ├── utils/
│   │   │       └── chunking.py
│   │   │
│   │   └── main.py
│   │
│   ├── uploads/
│   ├── vectordb/
│   └── rag.db
│
├── frontend/
│   └── app.py
│
├── requirements.txt
└── README.md


⚙️ System Architecture
Upload Pipeline
PDF Upload
    ↓
PDF Text Extraction
    ↓
Document Chunking
    ↓
Embedding Generation
    ↓
Store Embeddings in ChromaDB

Retrieval Pipeline
User Query
    ↓
Generate Query Embedding
    ↓
Semantic Search in ChromaDB
    ↓
Retrieve Relevant Chunks
    ↓
Send Context to OpenAI LLM
    ↓
Generate Context-Aware Response

🔄 Conversational Flow
User Question
    ↓
Retrieve Chat History
    ↓
Retrieve Relevant Chunks
    ↓
Construct Prompt
    ↓
OpenAI Response Generation
    ↓
Store Conversation in SQLite
    ↓
Display Answer + Sources

🧩 Chunking Strategy

The uploaded PDF documents are split into smaller chunks before embedding generation.

Why Chunking?

Large documents cannot be directly processed efficiently by embedding models or LLMs.

Chunking improves:

Retrieval accuracy
Semantic relevance
Context quality
Token efficiency
Strategy Used
Fixed-size chunking
Sequential text splitting
Optimized chunk sizes for semantic search
🔍 Retrieval Strategy

The application uses:

Dense vector embeddings
Cosine similarity search
ChromaDB semantic retrieval
Retrieval Process
Convert query into embedding
Search nearest vectors in ChromaDB
Retrieve top relevant chunks
Send chunks to OpenAI model
💬 Conversational Memory

Chat history is stored in SQLite using SQLAlchemy.

Benefits
Persistent conversations
Context-aware follow-up questions
Better user experience
Multi-session memory
🔐 Authentication Flow
User Login
    ↓
Validate Credentials
    ↓
Generate JWT Token
    ↓
Store Token in Frontend Session
    ↓
Authenticated API Requests
📦 Installation
1️⃣ Clone Repository
git clone <repository-url>
cd production-rag-assistant
2️⃣ Create Virtual Environment
python -m venv venv
3️⃣ Activate Virtual Environment
Mac/Linux
source venv/bin/activate
Windows
venv\Scripts\activate
4️⃣ Install Dependencies
pip install -r requirements.txt
🔑 Environment Variables

Create a .env file inside backend:

OPENAI_API_KEY=your_openai_api_key
SECRET_KEY=your_secret_key
▶️ Running the Application
Start Backend
cd backend
uvicorn app.main:app --reload

Backend runs at:

http://127.0.0.1:8000
Start Frontend
cd frontend
streamlit run app.py

Frontend runs at:

http://localhost:8501
📚 API Endpoints
Authentication
Register User
POST /auth/register
Login User
POST /auth/login
Documents
Upload Documents
POST /documents/upload
Get Uploaded Documents
GET /documents
Delete Document
DELETE /documents/{filename}
Chat
Chat with Documents
POST /chat
🧪 Example Questions
AI Research PDF
Summarize the PDF
What is Artificial Intelligence?
Explain machine learning
What are the applications of AI?
Explain NLP from the document
Assessment PDF
What are the mandatory APIs?
What are the technical expectations?
Explain the core requirements
What documentation is required?
📸 Screenshots
Login Page

![alt text](image-1.png)

Upload Interface

![alt text](image-2.png)


Conversational Chat Interface

![alt text](image-3.png)



🚀 Future Improvements
Streaming Responses
Docker Compose
PostgreSQL Integration
Redis Caching
Background Task Queues
Cloud Deployment
Advanced Hybrid Search
Citation Highlighting
OCR Support
Role-based Access Control
📈 Scalability Considerations

## The system is designed to support:

Multiple users
Multiple documents
Persistent vector storage
Modular backend architecture
Scalable retrieval pipelines



## System Architecture

<img width="960" height="864" alt="diagram-export-25-05-2026-02_26_20" src="https://github.com/user-attachments/assets/f77b385d-d726-4088-8566-24c542741ede" />

##  live Demo 

https://appuction-rag-assistant-v9ncenjbjjtcfne7ub888t.streamlit.app/

## live Demonstartion of the application 
https://drive.google.com/file/d/1vJVc_uYnP3y8iqUjd_tAWLRBNdoEtbsB/view?usp=sharing




👨‍💻 Author

Sai Greeshma Kota

📄 License

This project is for educational and assessment purposes.

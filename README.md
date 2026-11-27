# Production RAG Assistant

A multi-user Retrieval-Augmented Generation (RAG) application for asking questions about uploaded PDF documents. The project combines a FastAPI backend, Streamlit interface, ChromaDB vector search, Sentence Transformers embeddings, SQLite persistence and an LLM response layer.

## What it demonstrates

- PDF ingestion and text extraction
- Recursive text chunking and dense semantic retrieval
- User-authenticated REST APIs with JWT
- Context-grounded LLM responses with source names
- User-scoped conversational history with a bounded context window
- Basic API rate limiting
- Pytest, Ruff and GitHub Actions checks
- Docker Compose setup for the backend API

## Architecture

```mermaid
flowchart TD
    U[User] --> UI[Streamlit UI]
    UI --> API[FastAPI REST API]
    API --> AUTH[JWT Authentication]
    API --> INGEST[PDF Ingestion]
    INGEST --> EXTRACT[PDF Text Extraction]
    EXTRACT --> CHUNK[Recursive Chunking]
    CHUNK --> EMBED[Sentence Transformer Embeddings]
    EMBED --> CHROMA[(ChromaDB)]
    API --> RETRIEVE[User-filtered Vector Retrieval]
    RETRIEVE --> CHROMA
    RETRIEVE --> PROMPT[Context + Bounded Chat History]
    PROMPT --> LLM[OpenAI Chat Completion]
    LLM --> ANSWER[Answer + Source Names]
    API --> SQLITE[(SQLite User Database)]
```

## Retrieval configuration

The current implementation uses the following code-level configuration:

| Setting | Current value |
|---|---|
| Chunking | LangChain `RecursiveCharacterTextSplitter` |
| Chunk size | 1,000 characters |
| Chunk overlap | 200 characters |
| Embedding model | `sentence-transformers/all-MiniLM-L6-v2` |
| Vector store | ChromaDB persistent local collection |
| Retrieval | Dense vector similarity search |
| Top-k | 5 chunks |
| LLM provider | OpenAI |
| LLM model in current source | `gpt-3.5-turbo` |
| Maximum chat history | 12 messages per user/session |
| JWT expiry | 60 minutes by default; configurable |
| Rate limiting | 120 requests/minute default; stricter login/register limits |

These are implementation settings, not measured performance claims. No retrieval benchmark or faithfulness score is published yet. The next evaluation milestone is a manually reviewed set of 30 question/answer pairs with Hit Rate@K and answer faithfulness measurements.

## Repository structure

```text
production-rag-assistant/
├── backend/
│   └── app/
│       ├── api/routes/       # Authentication, documents and chat endpoints
│       ├── core/             # Database, JWT security and rate limits
│       ├── models/           # SQLAlchemy models
│       ├── schemas/          # API schemas
│       ├── services/         # PDF, LLM, memory and retrieval services
│       └── utils/            # Text chunking
├── frontend/                 # Streamlit application
├── tests/                    # Unit tests
├── .github/workflows/        # GitHub Actions
├── Dockerfile
├── docker-compose.yml
└── requirements.txt
```

## Run locally

### 1. Clone and create a virtual environment

```bash
git clone https://github.com/saigreeshmakota/production-rag-assistant.git
cd production-rag-assistant
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

### 2. Configure environment variables

Create `backend/.env` with:

```env
OPENAI_API_KEY=your_openai_api_key
SECRET_KEY=generate-a-random-secret-of-at-least-32-characters
ACCESS_TOKEN_EXPIRE_MINUTES=60
DATABASE_URL=sqlite:///./rag.db
```

Generate a secret with:

```bash
python -c "import secrets; print(secrets.token_urlsafe(48))"
```

Never commit `.env` or API keys.

### 3. Start the API

```bash
cd backend
uvicorn app.main:app --reload
```

API documentation: http://127.0.0.1:8000/docs

### 4. Start the Streamlit frontend

Open a second terminal from the repository root, activate the virtual environment, then run:

```bash
streamlit run frontend/app.py
```

The frontend expects the API at `http://127.0.0.1:8000`.

## Run with Docker Compose

The Compose setup starts the FastAPI backend and persists the SQLite database, uploaded files and ChromaDB data in Docker volumes. The Streamlit frontend is still started locally using the command above.

Create a root `.env` file from the example and configure real values:

```bash
cp .env.example .env
```

Then run:

```bash
docker compose up --build
```

Open http://127.0.0.1:8000/docs. Do not use the placeholder API key or placeholder JWT secret for a real deployment.

## Tests and code quality

The current automated unit tests cover:
- Empty input and configured chunk boundaries
- Chunk overlap configuration
- Chat history isolation between users
- Bounded conversational memory

Run locally from the repository root:

```bash
PYTHONPATH=backend pytest -q
ruff check backend/app tests --select E4,E7,E9
```

GitHub Actions runs these checks on pushes and pull requests. The test suite currently focuses on deterministic unit tests; API integration tests for authentication, uploads, retrieval and document ownership remain to be added.

## Security and current limitations

This is a learning and portfolio project, not a production security certification.

- JWT signing requires a `SECRET_KEY` of at least 32 characters. Tokens expire after 60 minutes by default.
- Rate limiting currently uses in-process memory. Use a shared Redis-backed limiter before deploying multiple workers or replicas.
- Chat memory is currently in-process and is not durable across server restarts. The history is scoped by user and session and capped at 12 messages.
- SQLite and a local ChromaDB directory are suitable for a small demo, not high-concurrency multi-instance workloads. A production deployment should consider PostgreSQL and a managed or clustered vector database.
- Document ownership and deletion need additional persistence and per-user file-path hardening before exposing the service to untrusted users.
- The current RAG retrieval is dense-vector-only. Hybrid BM25/vector retrieval and reranking are planned, not yet implemented.
- The current LLM call uses the OpenAI `gpt-3.5-turbo` model. Provider switching and a local Ollama fallback are future improvements, not current features.
- The API Compose service is containerized; the Streamlit frontend is currently run separately.

## Roadmap

- Add robust per-user document metadata and safe upload/delete paths
- Add auth, upload, retrieval and cross-user isolation integration tests
- Build a 30-question retrieval and answer-faithfulness evaluation set
- Compare dense retrieval with hybrid BM25 + vector search or reranking
- Make LLM providers configurable and add an optional local-model adapter
- Add PostgreSQL/Redis deployment profiles and production observability

## Screenshots

![Login page](image-1.png)
![Document upload](image-2.png)
![Chat interface](image-3.png)

## Demo

- Live application: https://appuction-rag-assistant-v9ncenjbjjtcfne7ub888t.streamlit.app/
- Video demonstration: https://drive.google.com/file/d/1vJVc_uYnP3y8iqUjd_tAWLRBNdoEtbsB/view?usp=sharing

## License

MIT License. See [LICENSE](LICENSE).

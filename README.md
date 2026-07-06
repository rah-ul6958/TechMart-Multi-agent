# Multi-Agent AI Customer Support Platform

Enterprise-grade AI customer support system with specialized agents, RAG, and sentiment analysis.

## Architecture

```
Customer → Next.js Frontend → FastAPI Backend → Auth → Conversation Manager
                                                          ↓
                                              Intent Detection Agent
                                                          ↓
                                                    Agent Router
                                                          ↓
                              ┌──────────┬──────────┬──────────┬──────────┬──────────┐
                              ↓          ↓          ↓          ↓          ↓          ↓
                          Billing   Technical   Product   Complaint    FAQ    Escalation
                              ↓          ↓          ↓          ↓          ↓          ↓
                                              RAG Engine
                                                  ↓
                                          Embedding Model → ChromaDB → Knowledge Base
                                                  ↓
                                                LLM
                                                  ↓
                                          Final Response + Sentiment
```

## Tech Stack

| Layer       | Technology                                          |
|-------------|-----------------------------------------------------|
| Frontend    | Next.js 15, React 19, TypeScript, TailwindCSS       |
| Backend     | Python FastAPI, Pydantic, Motor (async MongoDB)      |
| LLM         | Google Gemini (configurable)                         |
| Embeddings  | Gemini text-embedding-004                            |
| Vector DB   | ChromaDB (local)                                     |
| Database    | MongoDB                                             |
| Auth        | JWT + bcrypt                                         |
| Agents      | 6 specialized agents with own prompts/tools          |

## Project Structure

```
customer-support-ai/
├── backend/
│   ├── api/routes/          # REST API endpoints
│   │   ├── auth.py          # Register, login, refresh
│   │   ├── chat.py          # Chat, sessions, history
│   │   ├── admin.py         # Admin dashboard, reindex
│   │   ├── tickets.py       # Support tickets
│   │   ├── analytics.py     # Usage analytics
│   │   └── knowledge.py     # Upload/manage documents
│   ├── agents/              # Multi-agent system
│   │   ├── base_agent.py    # Base agent class
│   │   ├── billing/         # Billing agent
│   │   ├── technical/       # Technical support agent
│   │   ├── product/         # Product info agent
│   │   ├── complaint/       # Complaint handling agent
│   │   ├── faq/             # FAQ agent
│   │   ├── escalation/      # Ticket creation agent
│   │   ├── router/          # Intent detection + routing
│   │   └── memory/          # Conversation memory + sentiment
│   ├── rag/                 # RAG pipeline
│   │   ├── embeddings/      # Gemini embeddings
│   │   ├── vectorstore/     # ChromaDB wrapper
│   │   ├── ingestion.py     # Document chunking + ingestion
│   │   └── retriever.py     # Semantic retrieval
│   ├── database/
│   │   ├── models/schemas.py # Pydantic models
│   │   ├── connection.py    # MongoDB connection
│   │   └── repositories/    # Repository pattern
│   ├── auth/                # JWT authentication
│   ├── config/settings.py   # Environment config
│   ├── utils/               # LLM client, logger
│   ├── scripts/ingest.py    # CLI ingestion script
│   ├── main.py              # FastAPI app
│   ├── requirements.txt
│   └── .env
├── knowledge_base/          # Company documents
│   ├── FAQ.txt
│   ├── RefundPolicy.txt
│   ├── ShippingPolicy.txt
│   ├── Warranty.txt
│   ├── Pricing.txt
│   ├── Products.txt
│   └── UserManual.txt
└── README.md
```

## Setup

### 1. Configure environment

```bash
cp backend/.env.example backend/.env
```

Edit `backend/.env` and add your Gemini API key:
```
GEMINI_API_KEY=your-key-here
```

### 2. Backend setup

```bash
cd backend
python -m venv venv
venv\Scripts\activate  # Windows
pip install -r requirements.txt
```

### 3. Ingest knowledge base

```bash
python scripts/ingest.py ../knowledge_base
```

### 4. Start MongoDB

```bash
mongod
```

### 5. Run backend

```bash
# From project root
venv\Scripts\activate
uvicorn backend.main:app --reload --port 8000
```

API docs: http://localhost:8000/docs

### 6. Frontend setup (coming in Phase 6)

```bash
cd frontend
npm install
npm run dev
```

## API Endpoints

| Method | Endpoint                  | Description              |
|--------|---------------------------|--------------------------|
| POST   | /api/auth/register        | Register new user        |
| POST   | /api/auth/login           | Login + get tokens       |
| POST   | /api/auth/refresh         | Refresh access token     |
| GET    | /api/auth/me              | Get current user         |
| POST   | /api/chat/                | Send message             |
| GET    | /api/chat/sessions        | List user sessions       |
| GET    | /api/chat/history/:id     | Get session messages     |
| DELETE | /api/chat/sessions/:id    | Delete session           |
| POST   | /api/tickets/             | Create support ticket    |
| GET    | /api/tickets/             | List tickets             |
| GET    | /api/analytics/dashboard  | Analytics dashboard      |
| GET    | /api/admin/dashboard      | Admin dashboard          |
| POST   | /api/admin/reindex        | Re-index knowledge base  |
| POST   | /api/knowledge/upload     | Upload document          |
| GET    | /api/knowledge/documents  | List documents           |
| DELETE | /api/knowledge/docs/:file | Delete document          |

## Agent System

| Agent | Handles |
|-------|---------|
| Billing | Payments, subscriptions, invoices, refunds |
| Technical | Login, installation, errors, bugs |
| Product | Features, comparisons, recommendations |
| Complaint | Complaints, negative sentiment, escalations |
| FAQ | Policies, shipping, warranty, general questions |
| Escalation | Ticket creation, human handoff |

Multi-intent routing: queries touching multiple domains invoke multiple agents and merge responses.

Sentiment analysis triggers Complaint Agent for frustrated/angry customers.

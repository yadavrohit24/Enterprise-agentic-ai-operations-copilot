# Enterprise Agentic AI Operations Copilot

A modular starter project for an enterprise AI assistant that combines agent orchestration, retrieval-augmented generation, SQL analytics, MCP-ready tools, human approval, evaluation hooks, and observability.

## MVP capabilities
- FastAPI backend with health and chat endpoints.
- LangGraph workflow with intent routing to Knowledge, SQL Analytics, and Report nodes.
- Qdrant-backed vector retrieval interface (optional at runtime).
- PostgreSQL connection configuration and safe read-only SQL tool placeholder.
- Human approval gate for actions.
- MCP server starter exposing safe enterprise tools.
- Docker Compose for PostgreSQL, Qdrant, Redis, API, and MCP server.
- Pytest starter tests.

> This is a runnable engineering scaffold, not a production-certified system. Configure real credentials, add authentication/authorization, tenant isolation, robust SQL policy enforcement, monitoring, and evaluation before production use.

## Quick start

1. Copy `.env.example` to `.env` and add at least one LLM API key.
2. Start infrastructure:
   ```bash
   docker compose up -d postgres qdrant redis
   ```
3. Create environment and install:
   ```bash
   python -m venv .venv
   # Windows: .venv\Scripts\activate
   # macOS/Linux: source .venv/bin/activate
   pip install -r requirements.txt
   ```
4. Run API:
   ```bash
   uvicorn app.main:app --reload
   ```
5. Open `http://localhost:8000/docs`.

## Example request

```bash
curl -X POST http://localhost:8000/api/v1/chat \
  -H "Content-Type: application/json" \
  -d '{"message":"Summarize the latest customer complaints and prepare a report","user_id":"demo-user"}'
```

The starter workflow returns a structured plan and routes to placeholder tools. Add your real company data and credentials before expecting grounded answers.

## Project phases
1. Foundation: Python, FastAPI, config, logging, Docker.
2. Data layer: document ingestion, chunking, embeddings, Qdrant.
3. Agent layer: LangGraph router, RAG agent, SQL agent, report agent.
4. Tool layer: MCP tools and external integrations.
5. Trust layer: human approval, permissions, safe SQL, prompt-injection defenses.
6. Quality: Ragas, Pytest, Langfuse, tracing and cost/latency metrics.
7. Deployment: Docker image, CI/CD, AWS deployment.

## Safety design
- SQL is read-only by default; never expose arbitrary SQL execution to the model.
- External actions must require explicit human approval.
- Do not index secrets or sensitive personal data without authorization.
- Treat retrieved documents and tool outputs as untrusted data, not instructions.
- Add authentication, RBAC, audit logs, rate limits, and tenant isolation before production.

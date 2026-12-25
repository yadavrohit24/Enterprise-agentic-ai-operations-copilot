# 6-week implementation roadmap

## Week 1 — Foundation
- Python environment, FastAPI, Pydantic, Docker Compose.
- GitHub repository, README, health endpoint, tests.
- Learn async API patterns and configuration management.

## Week 2 — Enterprise data and RAG
- Ingest PDF/HTML/CSV documents.
- Parse, clean, chunk and attach metadata.
- Generate embeddings and store in Qdrant.
- Implement hybrid retrieval, reranking and source citations.
- Add tenant/role metadata filters.

## Week 3 — LangGraph agents
- Structured intent router.
- Knowledge agent and SQL analytics agent.
- Report agent and persistent conversation state.
- Add retries, timeouts and typed tool outputs.

## Week 4 — MCP and approvals
- Build MCP server with narrowly scoped tools.
- Add tool registry and permission checks.
- Add human approval for external actions.
- Add audit logs and idempotency keys.

## Week 5 — Evaluation and observability
- Create golden question/answer dataset.
- Evaluate retrieval and groundedness with Ragas.
- Trace requests with Langfuse/OpenTelemetry.
- Measure latency, token use, cost and tool success.
- Add unit and integration tests.

## Week 6 — Deployment and portfolio
- Harden Docker images and environment configuration.
- Add GitHub Actions CI.
- Deploy API and managed data services to AWS.
- Record demo, architecture diagram and API documentation.
- Publish measured results; never invent metrics.

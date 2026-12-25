# Architecture

```mermaid
flowchart TD
    U[Employee / User] --> API[FastAPI Gateway]
    API --> AUTH[Authentication + RBAC]
    AUTH --> LG[LangGraph Orchestrator]
    LG --> R[Intent Router]
    R --> K[Knowledge Agent]
    R --> S[SQL Analytics Agent]
    R --> W[Workflow / Report Agent]
    K --> RET[Hybrid Retrieval]
    RET --> Q[(Qdrant)]
    RET --> DOC[(Document Store)]
    S --> PG[(PostgreSQL Read-only Views)]
    W --> MCP[MCP Tool Gateway]
    MCP --> EXT[Approved Enterprise Tools]
    LG --> HITL[Human Approval Gate]
    LG --> OBS[Langfuse / OpenTelemetry]
    API --> REDIS[(Redis)]
```

## Request lifecycle
1. Authenticate user and load role/tenant context.
2. Validate request and apply rate limits.
3. LangGraph router selects a bounded workflow.
4. Agent retrieves data only within the user's authorization scope.
5. Tools return structured, auditable outputs.
6. Sensitive or external actions pause for human approval.
7. Response includes citations, tool trace metadata, and confidence/evaluation signals.

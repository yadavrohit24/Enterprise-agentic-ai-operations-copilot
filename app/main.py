from uuid import uuid4
from fastapi import FastAPI
from app.config import settings
from app.schemas import ChatRequest, ChatResponse, ApprovalRequest
from app.agents.graph import run_copilot

app = FastAPI(title=settings.app_name, version="0.1.0",
              description="Enterprise agentic AI operations copilot starter API")

@app.get("/health")
def health():
    return {"status": "ok", "environment": settings.environment}

@app.post(f"{settings.api_prefix}/chat", response_model=ChatResponse)
async def chat(request: ChatRequest):
    conversation_id = request.conversation_id or str(uuid4())
    result = await run_copilot(request.message, request.user_id, conversation_id)
    return ChatResponse(conversation_id=conversation_id, **result)

@app.post(f"{settings.api_prefix}/approvals")
async def submit_approval(request: ApprovalRequest):
    # TODO: persist approval decision and resume the paused LangGraph thread.
    return {"status": "recorded_for_demo", "request_id": request.request_id,
            "decision": request.decision, "approver_id": request.approver_id}

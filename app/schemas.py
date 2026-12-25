from pydantic import BaseModel, Field
from typing import Literal, Any

class ChatRequest(BaseModel):
    message: str = Field(min_length=2, max_length=8000)
    user_id: str = Field(default="demo-user", min_length=1, max_length=128)
    conversation_id: str | None = None

class ChatResponse(BaseModel):
    conversation_id: str
    answer: str
    route: str
    requires_approval: bool = False
    metadata: dict[str, Any] = {}

class ApprovalRequest(BaseModel):
    request_id: str
    decision: Literal["approve", "reject"]
    approver_id: str
    reason: str | None = None

from typing import TypedDict, Any

class CopilotState(TypedDict, total=False):
    message: str
    user_id: str
    conversation_id: str
    route: str
    answer: str
    context: list[str]
    tool_results: list[dict[str, Any]]
    requires_approval: bool

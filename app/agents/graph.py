from langgraph.graph import StateGraph, END
from app.agents.state import CopilotState
from app.agents.nodes import route_request, knowledge_node, sql_analytics_node, report_node

def build_graph():
    workflow = StateGraph(CopilotState)
    workflow.add_node("router", route_request)
    workflow.add_node("knowledge", knowledge_node)
    workflow.add_node("sql_analytics", sql_analytics_node)
    workflow.add_node("report", report_node)
    workflow.set_entry_point("router")
    workflow.add_conditional_edges(
        "router",
        lambda state: state["route"],
        {"knowledge": "knowledge", "sql_analytics": "sql_analytics", "report": "report"}
    )
    workflow.add_edge("knowledge", END)
    workflow.add_edge("sql_analytics", END)
    workflow.add_edge("report", END)
    return workflow.compile()

graph = build_graph()

async def run_copilot(message: str, user_id: str, conversation_id: str) -> dict:
    result = await graph.ainvoke({
        "message": message,
        "user_id": user_id,
        "conversation_id": conversation_id
    })
    return {
        "answer": result.get("answer", "No answer generated."),
        "route": result.get("route", "unknown"),
        "requires_approval": result.get("requires_approval", False),
        "metadata": {"workflow": "langgraph", "status": "starter"}
    }

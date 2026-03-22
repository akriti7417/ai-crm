from langgraph.graph import StateGraph
from app.agent.state import AgentState
from app.agent.tools import log_interaction_tool

# Node 1: Extract + Log
def log_node(state: AgentState):
    message = state["message"]

    result = log_interaction_tool(message)

    return {
        "structured_data": result,
        "intent": "log_interaction"
    }

# Build graph
builder = StateGraph(AgentState)

builder.add_node("log_interaction", log_node)

builder.set_entry_point("log_interaction")

graph = builder.compile()
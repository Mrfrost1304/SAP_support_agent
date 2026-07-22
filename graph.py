from langgraph.graph import StateGraph, START, END

from state.SupportAgentState import SupportAgentState
from nodes.intake_node import intake
from nodes.classification_node import classify_node
from nodes.priority_node import priority_node
from nodes.ticket_node import ticket_node
from nodes.kb_node import kb_node
from nodes.system_status_node import system_status_node
from nodes.draft_response_node import draft_response_node
from nodes.human_review_node import human_review_node
from nodes.final_node import final_node

from router.router import priority_router,route_after_draft

from langgraph.checkpoint.memory import InMemorySaver

memory = InMemorySaver()

builder = StateGraph(SupportAgentState)

builder.add_node("intake", intake)
builder.add_node("classify", classify_node)
builder.add_node("priority", priority_node)
builder.add_node("ticket", ticket_node)
builder.add_node("kb", kb_node)
builder.add_node("system_status", system_status_node)
builder.add_node("draft_response", draft_response_node)
builder.add_node("human_review", human_review_node)
builder.add_node("final", final_node)

builder.add_edge(START, "intake")
builder.add_edge("intake", "classify")
builder.add_edge("classify", "priority")

builder.add_conditional_edges(
    "priority",
    priority_router,
    {
        "ticket": "ticket",
        "kb": "kb",
    },
)

builder.add_edge("ticket", "kb")
builder.add_edge("kb", "system_status")
builder.add_edge("system_status", "draft_response")

builder.add_conditional_edges(
    "draft_response",
    route_after_draft,
    {
        "human_review": "human_review",
        "final": "final",
    },
)

builder.add_edge("human_review", "final")
builder.add_edge("final", END)

graph = builder.compile(checkpointer=memory)
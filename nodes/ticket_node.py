from state.SupportAgentState import SupportAgentState
from tools.tools import create_ticket

def ticket_node(state: SupportAgentState) -> dict:
    """
    Create a support ticket.
    """
    ticket_id = create_ticket.invoke(
        {
            "issue": state["user_issue"],
            "category": state["category"],
            "priority": state["priority"],
        }
    )

    return {
        "ticket_id": ticket_id,
        "needs_human_review": True
    }
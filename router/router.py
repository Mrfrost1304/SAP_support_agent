from state.SupportAgentState import SupportAgentState
def priority_router(state: SupportAgentState)-> str:
    priority=state['priority']
    if priority == "high":
        return "ticket"

    return "kb"

def route_after_draft(state: SupportAgentState):
    if state["needs_human_review"]:
        return "human_review"

    return "final"
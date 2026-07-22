from state.SupportAgentState import SupportAgentState

def final_node(state: SupportAgentState) -> dict:
    """
    Finalize the response when human review is not required.
    """

    return {
        "final_response": state["draft_response"]
    }
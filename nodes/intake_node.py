from state.SupportAgentState import SupportAgentState

def intake(state: SupportAgentState)-> dict:
    """

    Clean the user's issue before passing it to the next node.
    """

    # Step 1: Read the user issue

    # Step 2: Remove extra spaces

    # Step 3: Return only the updated field
    latest_message = state["messages"][-1]

    return {
        "user_issue": latest_message.content
    }
from state.SupportAgentState import SupportAgentState


def human_review_node(state: SupportAgentState) -> dict:
    """
    Simulate human approval of the AI-generated response.
    """

    print("\n========== AI Draft Response ==========")
    print(state["draft_response"])
    print("=======================================\n")

    while True:
        approval = input("Approve response? (yes/no): ").strip().lower()

        if approval in ("yes", "y"):
            return {
                "final_response": state["draft_response"]
            }

        elif approval in ("no", "n"):
            return {
                "final_response": "Response rejected. Please revise with more details."
            }

        else:
            print("Please enter 'yes' or 'no'.")
from state.SupportAgentState import SupportAgentState
from tools.tools import search_kb
def kb_node(state: SupportAgentState) -> dict:
    """
    Search the SAP Knowledge Base.
    """

    kb_result = search_kb.invoke(
        {
            "issue": state["user_issue"]
        }
    )

    return {
        "kb_result": kb_result
    }
from tools.tools import check_system_status
from state.SupportAgentState import SupportAgentState

def system_status_node(state: SupportAgentState) -> dict:
    """
    Check the status of the affected SAP system.
    """

    status = check_system_status.invoke(
        {
            "category": state["category"]
        }
    )

    return {
        "system_status": status
    }
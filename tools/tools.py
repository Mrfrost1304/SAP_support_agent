import random
from langchain_core.tools import tool
from dataset.data import SAP_KB, MOCK_STATUS


@tool
def search_kb(issue: str) -> str:
    """
    Search the SAP knowledge base for troubleshooting guidance.
    """

    issue = issue.lower()

    for keyword, solution in SAP_KB.items():
        if keyword in issue:
            return solution

    return "No matching knowledge base article found."


@tool
def create_ticket(issue: str, category: str, priority: str) -> str:
    """
    Create a support ticket.
    """

    ticket_id = f"INC-{random.randint(10000,99999)}"

    return ticket_id

@tool
def check_system_status(category: str) -> str:
    """
    Return the current status of the SAP system.
    """
    return MOCK_STATUS.get(category, "Unknown")

from prompts.prompts import draft_response_prompt
from state.SupportAgentState import SupportAgentState
from config.llm import llm
from langchain_core.output_parsers import StrOutputParser

def draft_response_node(state: SupportAgentState) -> dict:

    """
    Generate a technical draft response using Gemini.
    """
    draft_response_chain = (
            draft_response_prompt
            | llm
            | StrOutputParser()
    )

    response = draft_response_chain.invoke(
        {
            "user_issue": state["user_issue"],
            "category": state["category"],
            "priority": state["priority"],
            "kb_result": state.get("kb_result", "No KB article found."),
            "system_status": state.get("system_status", "Unknown"),
        }
    )

    return {
        "draft_response": response,
        "needs_human_review": state["priority"] == "high"
    }
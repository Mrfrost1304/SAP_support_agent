from typing import Optional,Annotated
from typing_extensions import TypedDict

from langgraph.graph.message import add_messages
from langchain_core.messages import BaseMessage

class SupportAgentState(TypedDict):
    """
    Shared state for the SAP Support Agent.
    Every LangGraph node receives this state,
    updates it, and passes it to the next node.
    """
    messages: Annotated[list[BaseMessage], add_messages]
    user_issue:str
    category:Optional[str]
    priority:Optional[str]
    kb_result: Optional[str]
    system_status: Optional[str]
    draft_response: Optional[str]
    final_response: Optional[str]
    ticket_id: Optional[str]
    needs_human_review: bool
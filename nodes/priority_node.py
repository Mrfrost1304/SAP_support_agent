from state.SupportAgentState import SupportAgentState
from prompts.prompts import priority_prompt
from langchain_core.output_parsers import StrOutputParser
from config.llm import llm

def priority_node(state: SupportAgentState)-> dict:
    """
    Set the priority 
    """
    priority_chain = priority_prompt | llm | StrOutputParser()
    user_issue=state['user_issue']
    response=priority_chain.invoke(
        {
            "user_issue": user_issue
        }
    )
    return {
        "priority": response.strip().lower(),
    }
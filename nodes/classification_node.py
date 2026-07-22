from state.SupportAgentState import SupportAgentState
from prompts.prompts import classification_prompt
from langchain_core.output_parsers import StrOutputParser
from config.llm import llm

def classify_node(state: SupportAgentState)-> dict:
    """
    Classify the user's SAP issue into one predefined category.
    """
    classification_chain = classification_prompt | llm | StrOutputParser()
    user_issue=state['user_issue']

    response=classification_chain.invoke(
        {
            "user_issue": user_issue
        }
    )
    return {
        "category": response.strip().lower(),
    }

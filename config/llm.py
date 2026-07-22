from langchain_google_genai import ChatGoogleGenerativeAI
from .settings import GOOGLE_API_KEY, TEMPERATURE, MODEL_NAME

llm = ChatGoogleGenerativeAI(
    api_key=GOOGLE_API_KEY,
    temperature=TEMPERATURE,
    model=MODEL_NAME,
    max_retries=3,
)
print(f"LLM setup done")

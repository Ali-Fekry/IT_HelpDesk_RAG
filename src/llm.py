from langchain_ollama import ChatOllama
from config import LLM_MODEL, TEMPERATURE

def get_llm():

    llm = ChatOllama(
        model=LLM_MODEL,
        temperature=TEMPERATURE,
    )

    return llm
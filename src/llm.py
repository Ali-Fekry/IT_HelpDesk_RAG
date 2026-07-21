from langchain_ollama import ChatOllama  #This class allows LangChain to communicate with a local LLM
from src.config import LLM_MODEL, TEMPERATURE #defined in the config file

#Define a function that creates and returns the Large Language Model (LLM).
def get_llm():

    #Create an instance of the local chat model.
    llm = ChatOllama(
        model=LLM_MODEL,
        temperature=TEMPERATURE,
    )

    return llm
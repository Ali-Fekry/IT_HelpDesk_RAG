from langchain_ollama import OllamaEmbeddings #This class allows us to generate vector embeddings using a local embedding model running through Ollama.
from src.config import EMBEDDING_MODEL #defined embedded model in the config file

#Define a function that creates and returns the embedding model.
def get_embedding_function():
    
    # Create an instance of the Ollama embedding model.
    # The model name is read from config.py.
    embeddings = OllamaEmbeddings(
        model=EMBEDDING_MODEL
    )

    return embeddings
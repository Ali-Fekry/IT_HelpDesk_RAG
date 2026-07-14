from langchain_ollama import OllamaEmbeddings
from config import EMBEDDING_MODEL


def get_embedding_function():
    """
    Create and return the embedding model.
    """

    embeddings = OllamaEmbeddings(
        model=EMBEDDING_MODEL
    )

    return embeddings
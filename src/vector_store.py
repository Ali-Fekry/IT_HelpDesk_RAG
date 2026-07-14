from langchain_community.vectorstores import Chroma
from embeddings import get_embedding_function
from config import CHROMA_PATH


##CHROMA_PATH = "chroma_db"


def create_vector_store(chunks):
    """
    Create a ChromaDB vector store from document chunks.
    """

    embedding_function = get_embedding_function()

    vector_store = Chroma.from_documents(
        documents=chunks,
        embedding=embedding_function,
        persist_directory=CHROMA_PATH,
    )

    return vector_store
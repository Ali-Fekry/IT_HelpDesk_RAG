from langchain_community.vectorstores import Chroma
from config import TOP_K, CHROMA_PATH
from embeddings import get_embedding_function

##CHROMA_PATH = "chroma_db"


def get_retriever():

    embedding_function = get_embedding_function()

    db = Chroma(
        persist_directory=CHROMA_PATH,
        embedding_function=embedding_function,
    )

    retriever = db.as_retriever(
        search_kwargs={"k": TOP_K}
    )

    return retriever
from langchain_community.vectorstores import Chroma #Import the Chroma vector database class from LangChain.
from src.config import TOP_K, CHROMA_PATH
from src.embeddings import get_embedding_function

##CHROMA_PATH = "chroma_db"

#Define a function that loads the vector database and returns a retriever object.
def get_retriever():

    embedding_function = get_embedding_function() # Create the embedding model to convert the user's question into a numerical vector

    db = Chroma(  #Load the existing Chroma vector database from disk
        persist_directory=CHROMA_PATH,
        embedding_function=embedding_function,
    )

    retriever = db.as_retriever(  #Convert the vector database into a retriever to embed the user's question and search the vector database then Returns the most semantically similar document chunks.
        search_kwargs={"k": TOP_K}  #Return only the TOP_K most relevant chunks.
    )

    return retriever
from langchain_community.vectorstores import Chroma #Import the Chroma vector database from LangChain that is responsible for storing document embeddings (vectors)
from RAG.embeddings import get_embedding_function #Import the function that creates and returns our embedding model.
from src.config import CHROMA_PATH #defined data path in the config file


##CHROMA_PATH = "chroma_db"

# Define a function that creates a vector database from the document chunks.
# The input 'chunks' is a list of LangChain Document objects
# produced by the chunking stage.
def create_vector_store(chunks):

    embedding_function = get_embedding_function()  # Initialize the embedding model which will convert each text chunk into a numerical vector

    vector_store = Chroma.from_documents(  # Create the Chroma vector database.
        documents=chunks, # The list of document chunks to store.
        embedding=embedding_function,  # The embedding model used to convert text into vectors.
        persist_directory=CHROMA_PATH,  # Folder where the database will be stored.
    )

    return vector_store
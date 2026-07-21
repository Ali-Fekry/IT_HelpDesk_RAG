from langchain_text_splitters import RecursiveCharacterTextSplitter   #This class is responsible for splitting large documents into smaller chunks
from src.config import CHUNK_SIZE, CHUNK_OVERLAP   #defined in the config file

# Define a function that receives a list of loaded documents.
# Each document is a LangChain Document object containing:
# - page_content: the extracted text
# - metadata: information such as source file and page number
def split_documents(documents):

    #Create a RecursiveCharacterTextSplitter object that determine how documents are divided
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=CHUNK_SIZE,  # Maximum number of characters allowed in each chunk.
        chunk_overlap=CHUNK_OVERLAP,  # Number of characters shared between consecutive chunks to help preserve context between chunks
        length_function=len, # built in Function used to measure the chunk size.
        is_separator_regex=False, # False means the separators are treated as normal text.
    )

    # Split all loaded documents into smaller chunks.
    # The output is still a list of LangChain Document objects,
    # but now each object contains only a portion of the original text.
    # The metadata (source file, page number, etc.) is automatically preserved.
    chunks = text_splitter.split_documents(documents)

    return chunks
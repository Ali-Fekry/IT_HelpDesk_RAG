from langchain_community.document_loaders import PyPDFDirectoryLoader   #open PDFs, read every page, extract texts, create document objects
from src.config import DATA_PATH     #path of the data defined in te config file

def load_documents():
    """
    Load all PDF documents from the data folder.
    """

    loader = PyPDFDirectoryLoader(DATA_PATH)  #load every document in the data folder

    documents = loader.load()    #load all documents into a list of documents

    print(f"✅ Loaded {len(documents)} document pages.")

    return documents            #return the list
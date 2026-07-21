from src.loader import load_documents #Import the function responsible for loading all PDF documents
from src.chunker import split_documents #Import the function that splits large documents into smaller chunks
from src.vector_store import create_vector_store # Import the function that creates the Chroma vector database and stores all document embeddings

print("=" * 60)
print("Loading documents...")
documents = load_documents() #Load all documents from the data folder and The output is a list of LangChain Document objects.

print("Splitting documents...")
chunks = split_documents(documents) # Split the loaded documents into smaller chunks. This improves retrieval accuracy because embeddings

print(f"Total chunks: {len(chunks)}")

print("Creating Chroma database...")
vector_store = create_vector_store(chunks) # Create the Chroma vector database.

print("\n✅ Vector database created successfully!")
print("=" * 60)
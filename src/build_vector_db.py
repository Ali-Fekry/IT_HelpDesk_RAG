from loader import load_documents
from chunker import split_documents
from vector_store import create_vector_store

print("=" * 60)
print("Loading documents...")
documents = load_documents()

print("Splitting documents...")
chunks = split_documents(documents)

print(f"Total chunks: {len(chunks)}")

print("Creating Chroma database...")
vector_store = create_vector_store(chunks)

print("\n✅ Vector database created successfully!")
print("=" * 60)
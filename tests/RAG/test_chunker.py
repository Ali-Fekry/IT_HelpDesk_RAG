from loader import load_documents
from chunker import split_documents

documents = load_documents()

chunks = split_documents(documents)

print("=" * 60)
print(f"Original documents: {len(documents)}")
print(f"Chunks created: {len(chunks)}")
print("=" * 60)

print("\nFirst Chunk:\n")
print(chunks[0].page_content)

print("\nMetadata:\n")
print(chunks[0].metadata)
from loader import load_documents

documents = load_documents()

print("=" * 60)
print(f"Total pages loaded: {len(documents)}")
print("=" * 60)

print("\nFirst Document:\n")

print(documents[0].page_content)

print("\nMetadata:\n")

print(documents[0].metadata)
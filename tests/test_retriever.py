from retriever import get_retriever

retriever = get_retriever()

question = "How do I reset my Windows password?"

results = retriever.invoke(question)

print("=" * 60)
print(f"Retrieved {len(results)} chunks")
print("=" * 60)

for i, doc in enumerate(results, start=1):
    print(f"\nResult {i}")
    print("-" * 40)
    print(doc.page_content)
    print("\nMetadata:")
    print(doc.metadata)
from embeddings import get_embedding_function

embedding_model = get_embedding_function()

vector = embedding_model.embed_query(
    "How do I reset my Windows password?"
)

print(type(vector))
print()

print(f"Vector length: {len(vector)}")

print()

print(vector[:10])
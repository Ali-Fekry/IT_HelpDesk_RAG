from src.retriever import get_retriever
from src.llm import get_llm
from src.prompt_builder import PROMPT_TEMPLATE


retriever = get_retriever()
llm = get_llm()

print("=" * 60)
print("🤖 IT Help Desk RAG Assistant")
print("Type 'exit' to quit.")
print("=" * 60)

while True:

    question = input("\nYou: ")

    if question.lower() == "exit":
        break

    # Retrieve relevant chunks
    results = retriever.invoke(question)

    # Build context
    context = "\n\n".join(
        [doc.page_content for doc in results]
    )

    # Create prompt
    prompt = PROMPT_TEMPLATE.format(
        context=context,
        question=question,
    )

    # Send to LLM
    response = llm.invoke(prompt)

    print("\nAssistant:\n")
    print(response.content)
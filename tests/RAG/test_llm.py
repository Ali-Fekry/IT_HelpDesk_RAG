from llm import get_llm

llm = get_llm()

response = llm.invoke("Hello! Who are you?")

print(response.content)
from langchain_ollama import ChatOllama

llm = ChatOllama(
    model="llama3.1",
    temperature=0
)

response = llm.invoke("Hello!")
print(response.content)
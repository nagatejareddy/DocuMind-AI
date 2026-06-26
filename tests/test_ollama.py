from llm.ollama_llm import OllamaLLM

llm = OllamaLLM()

answer = llm.invoke("What is Artificial Intelligence?")

print(answer)
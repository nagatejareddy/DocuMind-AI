"""
ollama_llm.py

Wrapper around Ollama Chat Model
"""

from langchain_ollama import ChatOllama


class OllamaLLM:
    def __init__(
        self,
        model: str = "llama3.1",
        temperature: float = 0.0,
    ):
        self.llm = ChatOllama(
            model=model,
            temperature=temperature,
        )

    def invoke(self, prompt):
        """
        Returns a string response.
        """
        response = self.llm.invoke(prompt)

        if hasattr(response, "content"):
            return response.content

        return str(response)

    def stream(self, prompt):
        """
        Stream tokens from Ollama.
        """
        for chunk in self.llm.stream(prompt):

            if hasattr(chunk, "content"):
                yield chunk.content
            else:
                yield str(chunk)

    def get_llm(self):
        """
        Returns the raw LangChain ChatOllama object.
        """
        return self.llm

    def health_check(self):
        """
        Verify that Ollama is running.
        """
        try:
            response = self.invoke("Hello")
            return True, response
        except Exception as e:
            return False, str(e)
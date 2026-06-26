from llm.ollama_llm import OllamaLLM


class LLMFactory:

    @staticmethod
    def create():
        return OllamaLLM()
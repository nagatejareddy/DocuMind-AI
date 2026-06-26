from rag.pipeline import RAGPipeline


class ChatChain:

    def __init__(

        self,

        vector_store,

        provider="openai",

    ):

        self.pipeline = RAGPipeline(

            vector_store,

            provider,

        )

    def chat(

        self,

        question,

    ):

        return self.pipeline.ask(

            question

        )
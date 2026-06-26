from prompts import RAG_PROMPT
from vectorstore.retriever import Retriever
from llm.factory import LLMFactory


class RAGPipeline:

    def __init__(self, vector_store):
        self.retriever = Retriever(vector_store)
        self.llm = LLMFactory.create()

    def ask(self, question):

        docs = self.retriever.retrieve(question)

        if not docs:
            return (
                "No relevant information found in the uploaded documents.",
                []
            )

        context = "\n\n".join(
            doc.page_content for doc in docs
        )

        prompt = RAG_PROMPT.invoke(
            {
                "context": context,
                "question": question,
            }
        )

        answer = self.llm.invoke(prompt)

        sources = [doc.metadata for doc in docs]

        return answer, sources
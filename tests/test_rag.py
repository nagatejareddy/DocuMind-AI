from rag.pipeline import RAGPipeline
from vectorstore.chroma_store import ChromaVectorStore

vector_db = ChromaVectorStore()

rag = RAGPipeline(
    vector_db.get_vector_store()
)

answer, sources = rag.ask("What is AI?")

print(answer)
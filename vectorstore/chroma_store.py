from pathlib import Path

from langchain_core.documents import Document
from langchain_chroma import Chroma

from embeddings.embedding_model import EmbeddingModel
from vectorstore.config import (
    COLLECTION_NAME,
    PERSIST_DIRECTORY,
)


class ChromaVectorStore:

    def __init__(self):

        Path(PERSIST_DIRECTORY).mkdir(
            exist_ok=True
        )

        self.embedding_model = (
            EmbeddingModel.get_model()
        )

        self.vector_store = Chroma(

            collection_name=COLLECTION_NAME,

            embedding_function=self.embedding_model,

            persist_directory=PERSIST_DIRECTORY,
        )

    def add_documents(self, chunks):

        documents = []

        for chunk in chunks:

            documents.append(

                Document(

                    page_content=chunk["text"],

                    metadata=chunk["metadata"]

                )

            )

        self.vector_store.add_documents(
            documents
        )

    def similarity_search(
        self,
        query,
        k=5,
    ):

        return self.vector_store.similarity_search(
            query,
            k=k,
        )

    def get_vector_store(self):

        return self.vector_store
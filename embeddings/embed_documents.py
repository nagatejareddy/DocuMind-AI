from embeddings.embedding_model import EmbeddingModel


class Embedder:

    def __init__(self):

        self.embedding_model = EmbeddingModel.get_model()

    def embed_documents(self, chunks):

        texts = []

        for chunk in chunks:

            texts.append(chunk["text"])

        embeddings = self.embedding_model.embed_documents(texts)

        return embeddings

    def embed_query(self, question):

        return self.embedding_model.embed_query(question)
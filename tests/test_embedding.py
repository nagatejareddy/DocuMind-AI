from embeddings.embedding_model import EmbeddingModel

embedding = EmbeddingModel.get_model()

vector = embedding.embed_query("What is Artificial Intelligence?")

print(len(vector))
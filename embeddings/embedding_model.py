from langchain_huggingface import HuggingFaceEmbeddings

from embeddings.config import (
    MODEL_NAME,
    DEVICE,
    NORMALIZE_EMBEDDINGS,
)


class EmbeddingModel:
    """
    Singleton wrapper around HuggingFace embeddings.
    """

    _model = None

    @classmethod
    def get_model(cls):

        if cls._model is None:

            cls._model = HuggingFaceEmbeddings(

                model_name=MODEL_NAME,

                model_kwargs={
                    "device": DEVICE
                },

                encode_kwargs={
                    "normalize_embeddings": NORMALIZE_EMBEDDINGS
                },
            )

        return cls._model
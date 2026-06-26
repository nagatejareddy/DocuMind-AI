from langchain_text_splitters import RecursiveCharacterTextSplitter

from text_splitter.config import (
    CHUNK_SIZE,
    CHUNK_OVERLAP,
    SEPARATORS,
)


class DocumentSplitter:
    """
    Split extracted documents into
    overlapping chunks.
    """

    def __init__(
        self,
        chunk_size=CHUNK_SIZE,
        chunk_overlap=CHUNK_OVERLAP,
    ):

        self.splitter = RecursiveCharacterTextSplitter(
            chunk_size=chunk_size,
            chunk_overlap=chunk_overlap,
            separators=SEPARATORS,
            length_function=len,
            is_separator_regex=False,
        )

    def split_documents(self, documents):

        chunks = []

        for document in documents:

            text = document["text"]

            metadata = document["metadata"]

            split_text = self.splitter.split_text(text)

            for chunk_id, chunk in enumerate(split_text):

                chunks.append(
                    {
                        "text": chunk,
                        "metadata": {
                            **metadata,
                            "chunk_id": chunk_id + 1,
                        },
                    }
                )

        return chunks
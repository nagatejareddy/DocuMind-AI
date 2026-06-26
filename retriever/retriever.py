class DocumentRetriever:

    def __init__(self, vector_store):

        self.retriever = vector_store.as_retriever(

            search_type="similarity",

            search_kwargs={
                "k":5
            }
        )

    def retrieve(self, question):

        return self.retriever.invoke(question)
from vectorstore.config import TOP_K


class Retriever:

    def __init__(self, vector_store):

        self.retriever = (

            vector_store.as_retriever(

                search_type="similarity",

                search_kwargs={

                    "k": TOP_K

                }

            )

        )

    def retrieve(self, question):

        return self.retriever.invoke(
            question
        )
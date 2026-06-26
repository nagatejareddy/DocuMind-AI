from langchain_core.documents import Document


def print_documents(documents):

    for i, doc in enumerate(documents):

        print("=" * 80)

        print(f"Document {i+1}")

        print(doc.metadata)

        print()

        print(doc.page_content[:500])
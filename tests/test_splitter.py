from pathlib import Path
from document_loader.loader import load_document
from text_splitter.splitter import DocumentSplitter

docs = load_document(Path("uploads/ai.pdf"))

splitter = DocumentSplitter()

chunks = splitter.split_documents(docs)

print(len(chunks))
print(chunks[0])
from pathlib import Path
from document_loader.loader import load_document

docs = load_document(Path("uploads/ai.pdf"))
print(docs)
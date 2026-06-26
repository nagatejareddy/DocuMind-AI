from pathlib import Path

from document_loader.pdf_loader import load_pdf
from document_loader.docx_loader import load_docx
from document_loader.txt_loader import load_txt
from document_loader.markdown_loader import load_markdown


SUPPORTED_EXTENSIONS = {
    ".pdf": load_pdf,
    ".docx": load_docx,
    ".txt": load_txt,
    ".md": load_markdown,
}


def load_document(file_path: Path):
    """
    Automatically load document based on extension.
    """

    extension = file_path.suffix.lower()

    loader = SUPPORTED_EXTENSIONS.get(extension)

    if loader is None:
        raise ValueError(
            f"Unsupported document type: {extension}"
        )

    return loader(file_path)
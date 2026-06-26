from pathlib import Path
from pypdf import PdfReader


def load_pdf(file_path: Path):
    """
    Extract text page by page from PDF.

    Returns
    -------
    list
    """

    reader = PdfReader(str(file_path))

    documents = []

    for page_number, page in enumerate(reader.pages):

        text = page.extract_text()

        if not text:
            continue

        documents.append(
            {
                "text": text,
                "metadata": {
                    "source": file_path.name,
                    "page": page_number + 1,
                    "file_type": "pdf",
                },
            }
        )

    return documents
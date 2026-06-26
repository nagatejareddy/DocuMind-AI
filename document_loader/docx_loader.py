from pathlib import Path
from docx import Document


def load_docx(file_path: Path):

    document = Document(str(file_path))

    paragraphs = []

    for para in document.paragraphs:

        if para.text.strip():

            paragraphs.append(para.text)

    text = "\n".join(paragraphs)

    return [
        {
            "text": text,
            "metadata": {
                "source": file_path.name,
                "file_type": "docx",
            },
        }
    ]
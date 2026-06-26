from pathlib import Path
from typing import BinaryIO

UPLOAD_DIR = Path("uploads")

UPLOAD_DIR.mkdir(exist_ok=True)


def save_uploaded_file(uploaded_file: BinaryIO) -> Path:
    """
    Save uploaded file to uploads folder.

    Parameters
    ----------
    uploaded_file : UploadedFile

    Returns
    -------
    Path
        Saved file path.
    """

    file_path = UPLOAD_DIR / uploaded_file.name

    with open(file_path, "wb") as f:
        f.write(uploaded_file.getbuffer())

    return file_path
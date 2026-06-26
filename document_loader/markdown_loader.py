from pathlib import Path


def load_markdown(file_path: Path):

    with open(file_path, "r", encoding="utf-8") as f:

        text = f.read()

    return [
        {
            "text": text,
            "metadata": {
                "source": file_path.name,
                "file_type": "markdown",
            },
        }
    ]

import pymupdf
from docx import Document
from pathlib import Path


def extract_resume_text(file_path: str) -> str:
    path = Path(file_path)
    extension = path.suffix.lower()

    if extension == ".pdf":
        text = ""

        with pymupdf.open(file_path) as pdf:
            for page in pdf:
                text += page.get_text() + "\n"

        return text.strip()

    elif extension == ".docx":
        document = Document(file_path)

        paragraphs = [
            paragraph.text
            for paragraph in document.paragraphs
            if paragraph.text.strip()
        ]

        return "\n".join(paragraphs)

    raise ValueError("Only PDF and DOCX files are supported")

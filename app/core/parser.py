# Parser module
from pathlib import Path
import pdfplumber
from docx import Document


def parse_resume(file_path: str) -> dict:
    """
    Extract plain text from a resume (PDF or DOCX).
    Returns ATS-friendly output.
    """

    path = Path(file_path)

    if not path.exists():
        return {
            "text": "",
            "is_parseable": False,
            "file_type": None,
            "error": "File not found"
        }

    extension = path.suffix.lower()

    if extension == ".pdf":
        return _parse_pdf(path)

    elif extension == ".docx":
        return _parse_docx(path)

    else:
        return {
            "text": "",
            "is_parseable": False,
            "file_type": extension,
            "error": "Unsupported file format"
        }


def _parse_pdf(path: Path) -> dict:
    text = ""

    try:
        with pdfplumber.open(path) as pdf:
            for page in pdf.pages:
                page_text = page.extract_text()
                if page_text:
                    text += page_text + "\n"

        return {
            "text": text.strip(),
            "is_parseable": bool(text.strip()),
            "file_type": "pdf"
        }

    except Exception as e:
        return {
            "text": "",
            "is_parseable": False,
            "file_type": "pdf",
            "error": str(e)
        }


def _parse_docx(path: Path) -> dict:
    text = ""

    try:
        document = Document(path)
        for para in document.paragraphs:
            if para.text:
                text += para.text + "\n"

        return {
            "text": text.strip(),
            "is_parseable": bool(text.strip()),
            "file_type": "docx"
        }

    except Exception as e:
        return {
            "text": "",
            "is_parseable": False,
            "file_type": "docx",
            "error": str(e)
        }

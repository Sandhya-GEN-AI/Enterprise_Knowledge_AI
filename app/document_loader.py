
import logging
from pathlib import Path

import pymupdf

from app.preprocessing import clean_text


logger = logging.getLogger(__name__)


def load_text_file(file_path: Path) -> list[dict]:
    """Load and preprocess a plain text document."""

    raw_text = file_path.read_text(
        encoding="utf-8"
    )

    text = clean_text(raw_text)

    if not text:
        return []

    return [{
        "source": file_path.name,
        "text": text,
        "page": None,
        "file_type": "txt"
    }]


def load_pdf_file(file_path: Path) -> list[dict]:
    """Extract and preprocess text from each PDF page."""

    documents = []

    with pymupdf.open(str(file_path)) as pdf:

        if not pdf.is_pdf:
            raise ValueError("File is not a valid PDF")

        if pdf.needs_pass:
            raise ValueError("Password-protected PDF")

        for page_number, page in enumerate(
            pdf,
            start=1
        ):

            raw_text = page.get_text(
                "text",
                sort=True
            )

            text = clean_text(raw_text)

            if not text:
                continue

            documents.append({
                "source": file_path.name,
                "text": text,
                "page": page_number,
                "file_type": "pdf"
            })

    return documents


def load_documents(folder: Path) -> list[dict]:
    """Load and preprocess supported documents."""

    documents = []

    if not folder.is_dir():

        logger.warning(
            "Directory not found: %s",
            folder
        )

        return []

    for file_path in sorted(folder.iterdir()):

        if not file_path.is_file():
            continue

        suffix = file_path.suffix.lower()

        try:

            if suffix == ".txt":

                documents.extend(
                    load_text_file(file_path)
                )

            elif suffix == ".pdf":

                documents.extend(
                    load_pdf_file(file_path)
                )

        except (
            OSError,
            UnicodeError,
            ValueError,
            RuntimeError
        ) as error:

            logger.warning(
                "Unable to load %s: %s",
                file_path.name,
                error
            )

    return documents

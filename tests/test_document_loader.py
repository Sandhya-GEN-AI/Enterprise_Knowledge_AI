
import tempfile
import unittest
from pathlib import Path

import pymupdf

from app.document_loader import (
    load_documents,
    load_pdf_file,
    load_text_file
)

from app.retrieval import retrieve


class TestDocumentLoader(unittest.TestCase):

    def setUp(self):

        self.temp_dir = tempfile.TemporaryDirectory()
        self.folder = Path(self.temp_dir.name)

        self.pdf_path = self.folder / "sample.pdf"

        with pymupdf.open() as pdf:

            page = pdf.new_page()
            page.insert_text(
                (50, 50),
                "Medical insurance benefits"
            )

            pdf.new_page()

            page = pdf.new_page()
            page.insert_text(
                (50, 50),
                "Professional training reimbursement"
            )

            pdf.save(str(self.pdf_path))

    def tearDown(self):
        self.temp_dir.cleanup()

    def test_pdf_loading(self):

        documents = load_pdf_file(self.pdf_path)

        self.assertEqual(len(documents), 2)

    def test_pdf_page_numbers(self):

        documents = load_pdf_file(self.pdf_path)

        pages = [
            document["page"]
            for document in documents
        ]

        self.assertEqual(pages, [1, 3])

    def test_pdf_metadata(self):

        documents = load_pdf_file(self.pdf_path)

        self.assertEqual(
            documents[0]["source"],
            "sample.pdf"
        )

        self.assertEqual(
            documents[0]["file_type"],
            "pdf"
        )

    def test_text_extraction(self):

        documents = load_pdf_file(self.pdf_path)

        self.assertIn(
            "Medical insurance benefits",
            documents[0]["text"]
        )

    def test_text_file_loading(self):

        path = self.folder / "policy.txt"

        path.write_text(
            "Annual leave policy",
            encoding="utf-8"
        )

        documents = load_text_file(path)

        self.assertEqual(len(documents), 1)
        self.assertIsNone(documents[0]["page"])

    def test_invalid_pdf(self):

        path = self.folder / "invalid.pdf"

        path.write_text(
            "This is not a valid PDF.",
            encoding="utf-8"
        )

        with self.assertLogs(
            "app.document_loader",
            level="WARNING"
        ):
            documents = load_documents(self.folder)

        self.assertEqual(len(documents), 2)

    def test_empty_text_file(self):

        path = self.folder / "empty.txt"

        path.write_text("", encoding="utf-8")

        self.assertEqual(
            load_text_file(path),
            []
        )

    def test_unsupported_file(self):

        path = self.folder / "sample.csv"

        path.write_text(
            "name,department",
            encoding="utf-8"
        )

        documents = load_documents(self.folder)

        self.assertEqual(len(documents), 2)

    def test_retrieval_preserves_page(self):

        documents = load_documents(self.folder)

        results = retrieve(
            "professional training",
            documents
        )

        self.assertEqual(
            results[0]["page"],
            3
        )


if __name__ == "__main__":
    unittest.main()

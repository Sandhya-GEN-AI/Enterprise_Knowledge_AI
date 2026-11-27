
import unittest
import uuid

from pathlib import Path

from app.chunking import (
    fixed_size_chunking,
    overlapping_chunking,
    paragraph_aware_chunking,
    generate_chunk_id,
    chunk_documents
)

from app.document_loader import load_documents
from app.retrieval import retrieve


class TestChunking(unittest.TestCase):

    def setUp(self):

        self.document = {
            "source": "policy.pdf",
            "text": "one two three four five six",
            "page": 2,
            "file_type": "pdf"
        }

    # ----------------------------------------------
    # Fixed-size chunking tests
    # ----------------------------------------------

    def test_fixed_size_basic(self):

        result = fixed_size_chunking(
            "one two three four five six",
            2
        )

        self.assertEqual(
            result,
            ["one two", "three four", "five six"]
        )

    def test_fixed_size_remaining_words(self):

        result = fixed_size_chunking(
            "one two three four five",
            2
        )

        self.assertEqual(
            result,
            ["one two", "three four", "five"]
        )

    def test_fixed_size_short_text(self):

        result = fixed_size_chunking(
            "Employee benefits",
            100
        )

        self.assertEqual(
            result,
            ["Employee benefits"]
        )

    def test_fixed_size_empty_text(self):

        self.assertEqual(
            fixed_size_chunking("", 10),
            []
        )

    def test_fixed_size_invalid_size(self):

        with self.assertRaises(ValueError):

            fixed_size_chunking("Employee benefits", 0)

    def test_fixed_size_invalid_input(self):

        with self.assertRaises(TypeError):

            fixed_size_chunking(123, 10)

    # ----------------------------------------------
    # Overlapping chunking tests
    # ----------------------------------------------

    def test_overlap_basic(self):

        result = overlapping_chunking(
            "one two three four five six seven eight",
            4,
            2
        )

        self.assertEqual(
            result,
            [
                "one two three four",
                "three four five six",
                "five six seven eight"
            ]
        )

    def test_overlap_zero(self):

        text = "one two three four five six"

        self.assertEqual(
            overlapping_chunking(text, 2, 0),
            fixed_size_chunking(text, 2)
        )

    def test_overlap_short_text(self):

        result = overlapping_chunking(
            "Employee benefits",
            100,
            20
        )

        self.assertEqual(
            result,
            ["Employee benefits"]
        )

    def test_overlap_empty_text(self):

        self.assertEqual(
            overlapping_chunking("", 10, 2),
            []
        )

    def test_overlap_invalid_value(self):

        for overlap in [-1, 5, 6]:

            with self.subTest(overlap=overlap):

                with self.assertRaises(ValueError):

                    overlapping_chunking(
                        "Employee benefits",
                        5,
                        overlap
                    )

    def test_overlap_no_redundant_tail(self):

        result = overlapping_chunking(
            "one two three four",
            4,
            2
        )

        self.assertEqual(
            result,
            ["one two three four"]
        )

    # ----------------------------------------------
    # Paragraph-aware chunking tests
    # ----------------------------------------------

    def test_paragraph_preservation(self):

        text = (
            "Annual leave policy.\n\n"
            "Medical insurance benefits."
        )

        result = paragraph_aware_chunking(
            text,
            4,
            1
        )

        self.assertEqual(
            result,
            [
                "Annual leave policy.",
                "Medical insurance benefits."
            ]
        )

    def test_paragraph_combination(self):

        result = paragraph_aware_chunking(
            "Annual leave.\n\nSick leave.\n\nRemote work.",
            4,
            1
        )

        self.assertEqual(
            result,
            [
                "Annual leave.\n\nSick leave.",
                "Remote work."
            ]
        )

    def test_paragraph_oversized(self):

        text = "one two three four five six seven eight"

        self.assertEqual(
            paragraph_aware_chunking(text, 4, 2),
            overlapping_chunking(text, 4, 2)
        )

    def test_paragraph_empty_text(self):

        self.assertEqual(
            paragraph_aware_chunking("  \n\n  ", 10, 2),
            []
        )

    def test_paragraph_maximum_size(self):

        text = (
            "Annual leave.\n\n"
            "one two three four five six seven eight"
            "\n\nRemote work."
        )

        chunks = paragraph_aware_chunking(
            text,
            4,
            2
        )

        self.assertTrue(chunks)

        for chunk in chunks:

            self.assertGreater(len(chunk.split()), 0)

            self.assertLessEqual(
                len(chunk.split()),
                4
            )

    # ----------------------------------------------
    # Deterministic chunk ID tests
    # ----------------------------------------------

    def test_chunk_id_deterministic(self):

        first = generate_chunk_id(
            "policy.pdf", 2, 0, "Annual leave"
        )

        second = generate_chunk_id(
            "policy.pdf", 2, 0, "Annual leave"
        )

        self.assertEqual(first, second)

    def test_chunk_id_valid_uuid(self):

        chunk_id = generate_chunk_id(
            "policy.pdf", 2, 0, "Annual leave"
        )

        parsed_id = uuid.UUID(chunk_id)

        self.assertEqual(parsed_id.version, 5)

    def test_chunk_id_different_metadata(self):

        original = generate_chunk_id(
            "policy.pdf", 2, 0, "Annual leave"
        )

        variations = [
            ("other.pdf", 2, 0, "Annual leave"),
            ("policy.pdf", 3, 0, "Annual leave"),
            ("policy.pdf", 2, 1, "Annual leave"),
            ("policy.pdf", 2, 0, "Sick leave")
        ]

        for values in variations:

            with self.subTest(values=values):

                self.assertNotEqual(
                    original,
                    generate_chunk_id(*values)
                )

    # ----------------------------------------------
    # Document chunking and metadata tests
    # ----------------------------------------------

    def test_document_metadata_preservation(self):

        chunks = chunk_documents(
            [self.document],
            chunk_size=2,
            overlap=0,
            strategy="fixed"
        )

        self.assertEqual(len(chunks), 3)

        for index, chunk in enumerate(chunks):

            self.assertEqual(
                chunk["source"],
                "policy.pdf"
            )

            self.assertEqual(chunk["page"], 2)

            self.assertEqual(chunk["file_type"], "pdf")

            self.assertEqual(
                chunk["chunk_index"],
                index
            )

            self.assertEqual(chunk["word_count"], 2)

            self.assertEqual(
                chunk["chunking_strategy"],
                "fixed"
            )

            self.assertIn("chunk_id", chunk)

    def test_document_not_modified(self):

        original = self.document.copy()

        chunk_documents(
            [self.document],
            chunk_size=2,
            overlap=0,
            strategy="fixed"
        )

        self.assertEqual(
            self.document,
            original
        )

    def test_document_invalid_strategy(self):

        with self.assertRaises(ValueError):

            chunk_documents(
                [self.document],
                strategy="invalid"
            )

    def test_document_empty_collection(self):

        self.assertEqual(
            chunk_documents([]),
            []
        )

    # ----------------------------------------------
    # End-to-end integration test
    # ----------------------------------------------

    def test_chunk_based_retrieval(self):

        data_dir = (
            Path(__file__).resolve().parent.parent
            / "data"
            / "raw"
        )

        documents = load_documents(data_dir)

        self.assertEqual(len(documents), 6)

        chunks = chunk_documents(
            documents,
            chunk_size=20,
            overlap=5,
            strategy="paragraph"
        )

        self.assertTrue(chunks)

        ids = [
            chunk["chunk_id"]
            for chunk in chunks
        ]

        self.assertEqual(
            len(ids),
            len(set(ids))
        )

        results = retrieve(
            "professional training",
            chunks,
            top_k=2
        )

        self.assertTrue(results)

        self.assertTrue(
            any(
                result["source"] == "employee_handbook.pdf"
                and result["page"] == 2
                for result in results
            )
        )

        for result in results:

            self.assertIn("chunk_id", result)

            self.assertIn("score", result)

            self.assertLessEqual(
                result["word_count"],
                20
            )


if __name__ == "__main__":
    unittest.main()

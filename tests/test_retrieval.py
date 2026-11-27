import unittest
from pathlib import Path

from app.retrieval import (
    tokenize,
    load_documents,
    retrieve
)


BASE_DIR = Path(__file__).resolve().parent.parent


class TestRetrieval(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        cls.documents = load_documents(
            BASE_DIR / "data" / "raw"
        )

    def test_tokenization(self):
        result = tokenize("Annual leave is 18 days!")

        expected = {"annual", "leave", "18", "days"}

        self.assertEqual(result, expected)

    def test_document_loading(self):
        self.assertEqual(len(self.documents), 6)

    def test_leave_retrieval(self):
        results = retrieve(
            "annual leave", self.documents
        )

        self.assertEqual(
            results[0]["source"],
            "leave_policy.txt"
        )

        self.assertEqual(results[0]["score"], 1.0)

    def test_remote_work_retrieval(self):
        results = retrieve(
            "remote work", self.documents
        )

        self.assertEqual(
            results[0]["source"],
            "remote_work_policy.txt"
        )

    def test_security_retrieval(self):
        results = retrieve(
            "passwords", self.documents
        )

        self.assertEqual(
            results[0]["source"],
            "security_policy.txt"
        )

    def test_unknown_query(self):
        results = retrieve(
            "cafeteria menu", self.documents
        )

        self.assertEqual(results, [])

    def test_empty_query(self):
        results = retrieve("", self.documents)

        self.assertEqual(results, [])

    def test_top_k(self):
        results = retrieve(
            "employees",
            self.documents,
            top_k=1
        )

        self.assertEqual(len(results), 1)


if __name__ == "__main__":
    unittest.main()
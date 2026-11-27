
import re

from app.document_loader import load_documents


STOP_WORDS = {
    "a", "an", "the", "is", "are", "of",
    "for", "to", "in", "and", "with",
    "how", "many", "can", "i", "do",
    "what", "must", "per", "me", "my"
}


def tokenize(text: str) -> set[str]:
    """Convert text into unique searchable words."""

    words = re.findall(
        r"[a-z0-9]+",
        text.lower()
    )

    return set(words) - STOP_WORDS


def retrieve(
    query: str,
    documents: list[dict],
    top_k: int = 2
) -> list[dict]:
    """Retrieve documents using keyword overlap."""

    query_tokens = tokenize(query)

    if not query_tokens or top_k <= 0:
        return []

    results = []

    for document in documents:

        document_tokens = tokenize(
            document["text"]
        )

        common_words = (
            query_tokens & document_tokens
        )

        score = (
            len(common_words) / len(query_tokens)
        )

        if score > 0:

            results.append({
                **document,
                "score": score
            })

    results.sort(
        key=lambda item: item["score"],
        reverse=True
    )

    return results[:top_k]

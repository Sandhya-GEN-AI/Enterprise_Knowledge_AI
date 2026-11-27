
import re
import json
import uuid


# --------------------------------------------------
# 1. Fixed-size chunking
# --------------------------------------------------

def fixed_size_chunking(
    text: str,
    chunk_size: int = 100
) -> list[str]:
    """Split text into fixed-size word chunks."""

    if not isinstance(text, str):
        raise TypeError("Input text must be a string")

    if type(chunk_size) is not int:
        raise TypeError("Chunk size must be an integer")

    if chunk_size <= 0:
        raise ValueError(
            "Chunk size must be greater than zero"
        )

    words = text.split()

    if not words:
        return []

    chunks = []

    for start in range(0, len(words), chunk_size):

        end = start + chunk_size

        chunk_words = words[start:end]

        chunks.append(" ".join(chunk_words))

    return chunks


# --------------------------------------------------
# 2. Overlapping chunking
# --------------------------------------------------

def overlapping_chunking(
    text: str,
    chunk_size: int = 100,
    overlap: int = 20
) -> list[str]:
    """Split text into overlapping word chunks."""

    if not isinstance(text, str):
        raise TypeError("Input text must be a string")

    if type(chunk_size) is not int:
        raise TypeError("Chunk size must be an integer")

    if type(overlap) is not int:
        raise TypeError("Overlap must be an integer")

    if chunk_size <= 0:
        raise ValueError(
            "Chunk size must be greater than zero"
        )

    if overlap < 0 or overlap >= chunk_size:
        raise ValueError(
            "Overlap must be between 0 and chunk size - 1"
        )

    words = text.split()

    if not words:
        return []

    chunks = []

    step = chunk_size - overlap

    for start in range(0, len(words), step):

        end = start + chunk_size

        chunk_words = words[start:end]

        chunks.append(" ".join(chunk_words))

        if end >= len(words):
            break

    return chunks


# --------------------------------------------------
# 3. Paragraph-aware chunking
# --------------------------------------------------

def paragraph_aware_chunking(
    text: str,
    chunk_size: int = 100,
    overlap: int = 20
) -> list[str]:
    """Create chunks while preserving paragraph boundaries."""

    if not isinstance(text, str):
        raise TypeError("Input text must be a string")

    if type(chunk_size) is not int:
        raise TypeError("Chunk size must be an integer")

    if type(overlap) is not int:
        raise TypeError("Overlap must be an integer")

    if chunk_size <= 0:
        raise ValueError(
            "Chunk size must be greater than zero"
        )

    if overlap < 0 or overlap >= chunk_size:
        raise ValueError(
            "Overlap must be between 0 and chunk size - 1"
        )

    # Standardize line endings
    text = text.replace("\r\n", "\n")
    text = text.replace("\r", "\n")

    # Identify nonempty paragraphs
    paragraphs = [
        paragraph.strip()
        for paragraph in re.split(
            r"\n[ \t]*\n+", text
        )
        if paragraph.strip()
    ]

    chunks = []

    current_paragraphs = []

    current_word_count = 0

    for paragraph in paragraphs:

        paragraph_word_count = len(
            paragraph.split()
        )

        # Handle oversized paragraphs
        if paragraph_word_count > chunk_size:

            if current_paragraphs:

                chunks.append(
                    "\n\n".join(current_paragraphs)
                )

                current_paragraphs = []
                current_word_count = 0

            chunks.extend(
                overlapping_chunking(
                    paragraph,
                    chunk_size,
                    overlap
                )
            )

            continue

        # Start a new chunk when the limit is exceeded
        if (
            current_word_count
            + paragraph_word_count
            > chunk_size
        ):

            chunks.append(
                "\n\n".join(current_paragraphs)
            )

            current_paragraphs = []
            current_word_count = 0

        current_paragraphs.append(paragraph)

        current_word_count += paragraph_word_count

    # Save the final chunk
    if current_paragraphs:

        chunks.append(
            "\n\n".join(current_paragraphs)
        )

    return chunks


# --------------------------------------------------
# 4. Deterministic chunk ID generation
# --------------------------------------------------

def generate_chunk_id(
    source: str,
    page: int | None,
    chunk_index: int,
    text: str
) -> str:
    """Generate a deterministic UUID for a chunk."""

    identifier = json.dumps(
        [source, page, chunk_index, text],
        ensure_ascii=False,
        separators=(",", ":")
    )

    chunk_id = uuid.uuid5(
        uuid.NAMESPACE_URL,
        identifier
    )

    return str(chunk_id)


# --------------------------------------------------
# 5. Document chunking with metadata preservation
# --------------------------------------------------

def chunk_documents(
    documents: list[dict],
    chunk_size: int = 100,
    overlap: int = 20,
    strategy: str = "paragraph"
) -> list[dict]:
    """Convert document records into searchable chunks."""

    if strategy not in {
        "fixed",
        "overlap",
        "paragraph"
    }:
        raise ValueError(
            "Unsupported chunking strategy"
        )

    if type(chunk_size) is not int:
        raise TypeError(
            "Chunk size must be an integer"
        )

    if chunk_size <= 0:
        raise ValueError(
            "Chunk size must be greater than zero"
        )

    if type(overlap) is not int:
        raise TypeError(
            "Overlap must be an integer"
        )

    if strategy != "fixed":

        if overlap < 0 or overlap >= chunk_size:
            raise ValueError(
                "Overlap must be between 0 and chunk size - 1"
            )

    chunk_records = []

    for document in documents:

        text = document["text"]

        # Select the chunking strategy
        if strategy == "fixed":

            chunks = fixed_size_chunking(
                text,
                chunk_size
            )

        elif strategy == "overlap":

            chunks = overlapping_chunking(
                text,
                chunk_size,
                overlap
            )

        else:

            chunks = paragraph_aware_chunking(
                text,
                chunk_size,
                overlap
            )

        # Create structured chunk records
        for index, chunk_text in enumerate(chunks):

            chunk_id = generate_chunk_id(
                document["source"],
                document["page"],
                index,
                chunk_text
            )

            chunk_records.append({
                **document,
                "text": chunk_text,
                "chunk_id": chunk_id,
                "chunk_index": index,
                "word_count": len(chunk_text.split()),
                "chunking_strategy": strategy
            })

    return chunk_records


import re
import unicodedata


def normalize_unicode(text: str) -> str:
    """Normalize Unicode text using NFC."""

    return unicodedata.normalize("NFC", text)


def normalize_whitespace(text: str) -> str:
    """Normalize whitespace while preserving paragraphs."""

    # Standardize line endings
    text = text.replace("\r\n", "\n")
    text = text.replace("\r", "\n")

    # Replace repeated horizontal whitespace
    text = re.sub(r"[^\S\n]+", " ", text)

    # Remove spaces around line breaks
    text = re.sub(r" *\n *", "\n", text)

    # Reduce excessive blank lines
    text = re.sub(r"\n{3,}", "\n\n", text)

    return text.strip()


def remove_unwanted_characters(text: str) -> str:
    """Remove unwanted control characters."""

    # Remove leading byte order marks
    text = text.lstrip("\ufeff")

    # Convert vertical whitespace to line breaks
    text = text.replace("\v", "\n")
    text = text.replace("\f", "\n")

    # Remove unwanted control characters
    text = "".join(
        char
        for char in text
        if unicodedata.category(char) != "Cc"
        or char in "\n\t\r"
    )

    return text


def clean_text(text: str) -> str:
    """Apply the complete text preprocessing pipeline."""

    if not isinstance(text, str):
        raise TypeError("Input text must be a string")

    text = remove_unwanted_characters(text)
    text = normalize_unicode(text)
    text = normalize_whitespace(text)

    return text


from pathlib import Path

from app.document_loader import load_documents
from app.chunking import chunk_documents
from app.retrieval import retrieve


BASE_DIR = Path(__file__).resolve().parent.parent

DATA_DIR = BASE_DIR / "data" / "raw"

CHUNK_SIZE = 20

CHUNK_OVERLAP = 5

CHUNKING_STRATEGY = "paragraph"

TOP_K = 2


def main():

    print("Enterprise Knowledge AI - Day 4")

    # Step 1: Load and preprocess documents
    documents = load_documents(DATA_DIR)

    print(
        f"Loaded {len(documents)} document records."
    )

    if not documents:

        print("No documents available.")

        return

    # Step 2: Generate document chunks
    chunks = chunk_documents(
        documents,
        chunk_size=CHUNK_SIZE,
        overlap=CHUNK_OVERLAP,
        strategy=CHUNKING_STRATEGY
    )

    print(f"Generated {len(chunks)} chunks.")

    print(f"Chunk size: {CHUNK_SIZE} words")

    print(f"Chunk overlap: {CHUNK_OVERLAP} words")

    print(f"Chunking strategy: {CHUNKING_STRATEGY}")

    if not chunks:

        print("No searchable chunks available.")

        return

    # Step 3: Accept user queries
    while True:

        query = input(
            "\nAsk a question (or type exit): "
        )

        if query.strip().lower() == "exit":

            print("Goodbye!")

            break

        if not query.strip():

            print("Please enter a question.")

            continue

        # Step 4: Retrieve relevant chunks
        results = retrieve(
            query,
            chunks,
            top_k=TOP_K
        )

        if not results:

            print("No matching information found.")

            continue

        # Step 5: Display retrieved evidence
        print("\nRetrieved evidence:")

        for index, result in enumerate(
            results,
            start=1
        ):

            print(f"\nResult {index}")

            print(f"Source: {result['source']}")

            if result["page"] is not None:

                print(f"Page: {result['page']}")

            print(
                f"File type: {result['file_type']}"
            )

            print(
                f"Chunk ID: {result['chunk_id']}"
            )

            print(
                f"Chunk index: {result['chunk_index']}"
            )

            print(
                f"Word count: {result['word_count']}"
            )

            print(
                f"Strategy: {result['chunking_strategy']}"
            )

            print(
                f"Score: {result['score']:.2f}"
            )

            print(
                f"Content:\n{result['text']}"
            )


if __name__ == "__main__":
    main()

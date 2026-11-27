from pathlib import Path

from app.retrieval import load_documents, retrieve


BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data" / "raw"


def main():

    documents = load_documents(DATA_DIR)

    print("Enterprise Knowledge AI - Day 1")
    print(f"Loaded {len(documents)} documents.")

    if not documents:
        print("No documents available.")
        return

    while True:

        query = input("\nAsk a question (or type exit): ")

        if query.strip().lower() == "exit":
            print("Goodbye!")
            break

        if not query.strip():
            print("Please enter a question.")
            continue

        results = retrieve(query, documents, top_k=2)

        if not results:
            print("No matching information found.")
            continue

        print("\nRetrieved evidence:")

        for index, result in enumerate(results, start=1):

            print(f"\nResult {index}")
            print(f"Source: {result['source']}")
            print(f"Score: {result['score']:.2f}")
            print(f"Content:\n{result['text']}")


if __name__ == "__main__":
    main()
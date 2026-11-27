# Enterprise Knowledge AI - Architecture

## Current Architecture: Day 1

```mermaid
flowchart TD
    A[Company Policy Documents] --> B[Document Loader]
    B --> C[Document Tokenization]
    D[User Query] --> E[Query Tokenization]
    C --> F[Keyword Matching]
    E --> F
    F --> G[Relevance Scoring]
    G --> H[Top-K Ranking]
    H --> I[Retrieved Documents and Sources]
```

## Planned Advanced RAG Architecture

```mermaid
flowchart TD
    A[PDF and Company Documents] --> B[Document Ingestion]
    B --> C[Text Extraction]
    C --> D[Document Chunking]
    D --> E[BM25 Index]
    D --> F[Embedding Model]
    F --> G[Vector Database]

    H[User Query] --> I[BM25 Retrieval]
    H --> J[Semantic Retrieval]

    E --> I
    G --> J

    I --> K[Hybrid Result Fusion]
    J --> K

    K --> L[Reranking]
    L --> M[Context Assembly]
    M --> N[LLM Answer Generation]
    N --> O[Answer with Source Citations]
    O --> P[Evaluation]
```

## Current Components

### Document Loader

Loads text documents and stores their content
along with source filenames.

### Tokenization

Converts text into searchable words and removes
selected stop words.

### Retrieval Engine

Calculates keyword-overlap scores between the
query and documents.

### Ranking

Returns the highest-scoring documents.

### Application Interface

Provides a command-line interface for searching
the knowledge base.

### Testing

Uses Python unittest to verify retrieval behaviour.

## Future Engineering Components

- FastAPI backend
- Streamlit frontend
- Security and guardrails
- Logging and monitoring
- Evaluation pipeline
- Docker deployment

## Architecture Status

The current implementation supports baseline
document retrieval. Advanced RAG components
will be implemented incrementally.
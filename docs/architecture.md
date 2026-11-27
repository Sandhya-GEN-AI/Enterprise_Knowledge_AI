
# Enterprise Knowledge AI - System Architecture

## 1. Project Overview

Enterprise Knowledge AI is an enterprise document question-answering system being developed using Retrieval-Augmented Generation (RAG).

The system is designed to retrieve relevant information from enterprise documents and eventually generate evidence-grounded answers with source citations.

## 2. Day 1 - Baseline Document Retrieval

```mermaid
flowchart TD
    A[Company Policy Documents] --> B[Text Document Loader]
    B --> C[Document Tokenization]
    D[User Query] --> E[Query Tokenization]
    C --> F[Keyword Matching]
    E --> F
    F --> G[Relevance Scoring]
    G --> H[Top-K Ranking]
    H --> I[Retrieved Documents and Sources]
```

### Implemented Components

- TXT document ingestion
- Source filename extraction
- Text tokenization
- Stop-word removal
- Keyword matching
- Relevance scoring
- Top-K document ranking
- Command-line interface
- Automated testing

### Day 1 Testing Results

- Total tests: 8
- Passed: 8
- Failed: 0

## 3. Day 2 - Multi-format Document Ingestion

```mermaid
flowchart TD
    A[Raw Documents] --> B{File Type}

    B -->|TXT| C[Text File Loader]
    B -->|PDF| D[PyMuPDF Loader]
    B -->|Other| E[Skip Unsupported File]

    C --> F[Unified Document Records]
    D --> G[Page-wise Text Extraction]
    G --> H[Skip Empty Pages]
    H --> F

    F --> I[Document Tokenization]

    J[User Query] --> K[Query Tokenization]

    I --> L[Keyword Matching]
    K --> L

    L --> M[Relevance Scoring]
    M --> N[Top-K Ranking]
    N --> O[Retrieved Evidence with Metadata]
```

## 4. Current System Components

### 4.1 Document Loader

File: app/document_loader.py

Responsibilities:

- Identify supported document formats.
- Load TXT documents.
- Open PDF documents using PyMuPDF.
- Extract text from individual PDF pages.
- Preserve source filenames and page numbers.
- Identify document file types.
- Skip empty documents and pages.
- Log supported file-loading errors.
- Ignore unsupported file formats.

### 4.2 PDF Generator

File: scripts/create_sample_pdf.py

Responsibilities:

- Generate a fictional employee handbook.
- Create a controlled three-page PDF dataset.
- Support reproducible development and testing.

### 4.3 Retrieval Engine

File: app/retrieval.py

Responsibilities:

- Tokenize user queries and document text.
- Remove selected stop words.
- Calculate keyword-overlap scores.
- Rank matching document records.
- Return the Top-K results.
- Preserve original document metadata.

### 4.4 Application Interface

File: app/main.py

Responsibilities:

- Load available documents.
- Accept user queries.
- Execute keyword retrieval.
- Display retrieved evidence.
- Display source filenames.
- Display PDF page numbers when available.
- Display file types and relevance scores.
- Handle empty and unmatched queries.

## 5. Unified Document Structure

Each loaded document record contains:

| Field | Description |
|-------|-------------|
| source | Original document filename |
| text | Extracted document content |
| page | PDF page number or None for TXT |
| file_type | Document format |

Example PDF record:

```python
{
    "source": "employee_handbook.pdf",
    "text": "Professional training reimbursement...",
    "page": 2,
    "file_type": "pdf"
}
```

During retrieval, the relevance score is added without removing existing metadata.

Example retrieval result:

```python
{
    "source": "employee_handbook.pdf",
    "text": "Professional training reimbursement...",
    "page": 2,
    "file_type": "pdf",
    "score": 1.0
}
```

## 6. Current Data Flow

```mermaid
flowchart TD
    A[TXT and PDF Files] --> B[Document Loader]
    B --> C[Unified Document Records]
    C --> D[Retrieval Engine]
    E[User Query] --> D
    D --> F[Ranked Results]
    F --> G[Command-line Interface]
```

The current dataset contains four physical files and produces six searchable document records.

## 7. Error Handling

The current implementation supports:

- Missing document directory handling
- Empty TXT file handling
- Empty PDF page handling
- Invalid PDF handling
- Password-protected PDF rejection
- Unsupported file type handling
- Warning logging for supported exceptions

Original PDF page numbers are preserved even when empty pages are skipped.

## 8. Automated Testing

The application uses Python unittest.

Test files:

- tests/test_retrieval.py
- tests/test_document_loader.py

### Day 2 Test Coverage

- TXT document loading
- PDF document loading
- PDF text extraction
- PDF page number preservation
- PDF metadata extraction
- Empty page handling
- Invalid PDF handling
- Empty TXT file handling
- Unsupported file handling
- Metadata preservation during retrieval
- Text tokenization
- Keyword retrieval
- Empty query handling
- Unmatched query handling
- Top-K ranking

### Local Testing Results

| Development Stage | Total | Passed | Failed |
|-------------------|------:|-------:|-------:|
| Day 1 | 8 | 8 | 0 |
| Day 2 | 17 | 17 | 0 |

## 9. Planned Advanced RAG Architecture

The following architecture represents the planned system, not the current implementation.

```mermaid
flowchart TD
    A[Enterprise Documents] --> B[Document Ingestion]
    B --> C[Text Extraction]
    C --> D[Text Preprocessing]
    D --> E[Document Chunking]

    E --> F[BM25 Index]
    E --> G[Embedding Model]
    G --> H[Qdrant Vector Database]

    I[User Query] --> J[BM25 Retrieval]
    I --> K[Semantic Retrieval]

    F --> J
    H --> K

    J --> L[Hybrid Result Fusion]
    K --> L

    L --> M[Reranking]
    M --> N[Context Assembly]
    N --> O[LLM Answer Generation]
    O --> P[Answer with Source Citations]
    P --> Q[RAG Evaluation]
```

## 10. Future Engineering Components

- Advanced text preprocessing
- Document chunking
- Embedding generation
- Qdrant vector database
- BM25 retrieval
- Semantic retrieval
- Hybrid search
- Reranking
- LLM answer generation
- Source citations
- RAG evaluation
- FastAPI backend
- Streamlit frontend
- Security and guardrails
- Logging and monitoring
- Docker deployment

## 11. Architecture Status

Day 1: Completed baseline document retrieval.

Day 2: Completed TXT and PDF document ingestion with page-level metadata and keyword retrieval.

The current system retrieves supporting evidence but does not yet generate answers using an LLM.

Advanced RAG components will be implemented incrementally.

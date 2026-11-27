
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
- Top-K ranking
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

### Implemented Components

- TXT and PDF document ingestion
- Page-wise text extraction
- Source metadata preservation
- PDF page number preservation
- Empty document handling
- Invalid document handling
- Warning logging
- Page-aware keyword retrieval

### Day 2 Testing Results

- Total tests: 17
- Passed: 17
- Failed: 0

## 4. Day 3 - Text Preprocessing Architecture

```mermaid
flowchart TD
    A[Raw TXT and PDF Documents] --> B[Document Loader]
    B --> C[Raw Text Extraction]

    C --> D[Text Preprocessing]
    D --> E[Remove Unwanted Characters]
    E --> F[Unicode NFC Normalization]
    F --> G[Whitespace Normalization]

    G --> H{Text Empty}
    H -->|Yes| I[Skip Empty Record]
    H -->|No| J[Cleaned Document Records]

    J --> K[Document Tokenization]
    L[User Query] --> M[Query Tokenization]

    K --> N[Keyword Matching]
    M --> N

    N --> O[Relevance Scoring]
    O --> P[Top-K Ranking]
    P --> Q[Retrieved Evidence and Metadata]
```

### Implemented Components

- Unicode NFC normalization
- Whitespace normalization
- Tab normalization
- Line ending normalization
- Unwanted control character removal
- Leading BOM removal
- Paragraph boundary preservation
- Input validation
- Combined text cleaning pipeline
- Automatic document loader integration
- Automated preprocessing tests

## 5. Current System Components

### 5.1 Document Loader

File: app/document_loader.py

Responsibilities:

- Identify supported document formats.
- Read TXT documents.
- Extract text from PDF pages.
- Apply text preprocessing.
- Preserve source metadata.
- Skip empty cleaned records.
- Log supported file-loading errors.
- Ignore unsupported file formats.

### 5.2 Text Preprocessing Module

File: app/preprocessing.py

Functions:

| Function | Responsibility |
|----------|----------------|
| normalize_unicode | Apply NFC normalization |
| normalize_whitespace | Standardize spaces and line endings |
| remove_unwanted_characters | Remove unwanted control characters |
| clean_text | Execute the complete preprocessing pipeline |

The clean_text function validates the input type and applies the cleaning operations sequentially.

Only extracted text is modified. Original source files remain unchanged.

### 5.3 PDF Generator

File: scripts/create_sample_pdf.py

Responsibilities:

- Generate a fictional employee handbook.
- Create a controlled three-page PDF dataset.
- Support reproducible development and testing.

### 5.4 Retrieval Engine

File: app/retrieval.py

Responsibilities:

- Tokenize user queries and document text.
- Remove selected stop words.
- Calculate keyword-overlap scores.
- Rank matching documents.
- Return Top-K results.
- Preserve original document metadata.

### 5.5 Application Interface

File: app/main.py

Responsibilities:

- Load and preprocess available documents.
- Accept user queries.
- Execute keyword retrieval.
- Display retrieved evidence.
- Display source filenames.
- Display PDF page numbers when available.
- Display file types and relevance scores.
- Handle empty and unmatched queries.

## 6. Unified Document Structure

Each document record contains:

| Field | Description |
|-------|-------------|
| source | Original document filename |
| text | Cleaned document content |
| page | PDF page number or None for TXT |
| file_type | Document format |

Example document record:

```python
{
    "source": "employee_handbook.pdf",
    "text": "Professional training reimbursement...",
    "page": 2,
    "file_type": "pdf"
}
```

During retrieval, the relevance score is added without discarding existing metadata.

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

These are illustrative document records.

## 7. Text Preprocessing Design Decisions

### Unicode Normalization

NFC normalization standardizes canonically equivalent Unicode sequences while avoiding broader compatibility transformations.

### Whitespace Normalization

Repeated whitespace is normalized while retaining single line breaks and paragraph boundaries where supported by the extracted text.

### Control Character Handling

Unwanted Unicode control characters are removed. Tabs, newlines and carriage returns are retained for subsequent normalization.

Vertical tabs and form feeds are converted to newlines.

### Information Preservation

The cleaning rules preserve meaningful numerical values, punctuation, letter case and multilingual characters.

Source filenames, page numbers and file types remain unchanged.

### Known Limitations

The preprocessing module does not repair OCR errors, reconstruct complex tables or detect repeated headers and footers.

Whitespace normalization may remove meaningful indentation, and removing embedded control characters may join adjacent words.

## 8. Current Data Flow

```mermaid
flowchart TD
    A[TXT and PDF Files] --> B[Document Loader]
    B --> C[Text Extraction]
    C --> D[Text Preprocessing]
    D --> E[Cleaned Document Records]

    E --> F[Retrieval Engine]
    G[User Query] --> F

    F --> H[Ranked Results]
    H --> I[Command-line Interface]
```

The current dataset contains four physical files and produces six searchable document records.

## 9. Error Handling

The current implementation supports:

- Missing document directory handling
- Empty TXT file handling
- Empty PDF page handling
- Invalid PDF handling
- Password-protected PDF rejection
- Unsupported file type handling
- Invalid preprocessing input rejection
- Warning logging for supported exceptions

Original PDF page numbers are preserved even when empty pages are skipped.

## 10. Automated Testing

The application uses Python unittest.

### Test Modules

- tests/test_retrieval.py
- tests/test_document_loader.py
- tests/test_preprocessing.py

### Preprocessing Test Coverage

- Unicode normalization
- Multiple space normalization
- Tab normalization
- Line ending normalization
- Paragraph boundary preservation
- Control character removal
- BOM removal
- Vertical whitespace conversion
- Currency and numerical preservation
- Multilingual text preservation
- Empty input handling
- Whitespace-only input handling
- Invalid input handling
- Idempotency for a representative input
- TXT document loader integration

The integration test also verifies metadata preservation and that the original source file remains unchanged.

### Local Testing Results

| Development Stage | Total | Passed | Failed |
|-------------------|------:|-------:|-------:|
| Day 1 | 8 | 8 | 0 |
| Day 2 | 17 | 17 | 0 |
| Day 3 | 32 | 32 | 0 |

## 11. Planned Advanced RAG Architecture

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

## 12. Future Engineering Components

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

## 13. Architecture Status

Day 1: Completed baseline document retrieval.

Day 2: Completed TXT and PDF document ingestion with page-level metadata.

Day 3: Completed text preprocessing and document loader integration.

The current system retrieves supporting evidence but does not yet generate answers using an LLM.

Advanced RAG components will be implemented incrementally.

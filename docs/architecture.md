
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

### Testing Results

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

### Testing Results

- Total tests: 17
- Passed: 17
- Failed: 0

## 4. Day 3 - Text Preprocessing Architecture

```mermaid
flowchart TD
    A[Raw TXT and PDF Documents] --> B[Document Loader]
    B --> C[Raw Text Extraction]
    C --> D[Remove Unwanted Characters]
    D --> E[Unicode NFC Normalization]
    E --> F[Whitespace Normalization]
    F --> G{Text Empty}
    G -->|Yes| H[Skip Empty Record]
    G -->|No| I[Cleaned Document Records]
    I --> J[Document Tokenization]
    K[User Query] --> L[Query Tokenization]
    J --> M[Keyword Matching]
    L --> M
    M --> N[Relevance Scoring]
    N --> O[Top-K Ranking]
    O --> P[Retrieved Evidence]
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

### Testing Results

- Total tests: 32
- Passed: 32
- Failed: 0

## 5. Day 4 - Document Chunking Architecture

```mermaid
flowchart TD
    A[Preprocessed Document Records] --> B[Chunk Configuration]
    B --> C{Chunking Strategy}

    C -->|Fixed| D[Fixed Word Chunking]
    C -->|Overlap| E[Overlapping Word Chunking]
    C -->|Paragraph| F[Paragraph-aware Chunking]

    F --> G{Oversized Paragraph}
    G -->|Yes| E
    G -->|No| H[Group Paragraphs]

    D --> I[Generated Text Chunks]
    E --> I
    H --> I

    I --> J[Generate UUID5 Chunk IDs]
    J --> K[Preserve Source Metadata]
    K --> L[Searchable Chunk Records]

    L --> M[Chunk Tokenization]
    N[User Query] --> O[Query Tokenization]

    M --> P[Keyword Matching]
    O --> P

    P --> Q[Relevance Scoring]
    Q --> R[Top-K Ranking]
    R --> S[Retrieved Chunks and Metadata]
```

### Implemented Components

- Fixed-size word chunking
- Overlapping word chunking
- Paragraph-aware chunking
- Configurable chunk size and overlap
- Oversized paragraph handling
- Deterministic UUID5 generation
- Chunk metadata preservation
- Chunk-based retrieval
- Automated chunking tests

## 6. Current System Components

### 6.1 Document Loader

File: app/document_loader.py

Responsibilities:

- Identify supported document formats.
- Read TXT documents.
- Extract text from PDF pages.
- Apply preprocessing.
- Preserve source metadata.
- Skip empty cleaned records.
- Log supported file-loading errors.
- Ignore unsupported file formats.

### 6.2 Text Preprocessing Module

File: app/preprocessing.py

| Function | Responsibility |
|----------|----------------|
| normalize_unicode | Apply NFC normalization |
| normalize_whitespace | Standardize spaces and line endings |
| remove_unwanted_characters | Remove unwanted control characters |
| clean_text | Execute the complete preprocessing pipeline |

Original source files remain unchanged.

### 6.3 Document Chunking Module

File: app/chunking.py

| Function | Responsibility |
|----------|----------------|
| fixed_size_chunking | Generate fixed-word chunks |
| overlapping_chunking | Generate overlapping word chunks |
| paragraph_aware_chunking | Preserve paragraph boundaries where possible |
| generate_chunk_id | Generate deterministic UUID5 identifiers |
| chunk_documents | Convert document records into searchable chunk records |

### 6.4 Retrieval Engine

File: app/retrieval.py

Responsibilities:

- Tokenize user queries and chunk text.
- Remove selected stop words.
- Calculate keyword-overlap scores.
- Rank matching chunks.
- Return Top-K results.
- Preserve existing chunk metadata.

### 6.5 PDF Generator

File: scripts/create_sample_pdf.py

Responsibilities:

- Generate a fictional employee handbook.
- Create a controlled three-page PDF dataset.
- Support reproducible development and testing.

### 6.6 Application Interface

File: app/main.py

Responsibilities:

- Load and preprocess documents.
- Configure chunk size, overlap and strategy.
- Generate searchable chunks.
- Accept user queries.
- Execute chunk-based keyword retrieval.
- Display retrieved evidence and metadata.
- Handle empty and unmatched queries.

## 7. Unified Data Structures

### 7.1 Document Record

```python
{
    "source": "employee_handbook.pdf",
    "text": "Professional training reimbursement...",
    "page": 2,
    "file_type": "pdf"
}
```

### 7.2 Chunk Record

```python
{
    "source": "employee_handbook.pdf",
    "text": "Professional training reimbursement...",
    "page": 2,
    "file_type": "pdf",
    "chunk_id": "generated-uuid",
    "chunk_index": 0,
    "word_count": 3,
    "chunking_strategy": "paragraph"
}
```

### 7.3 Retrieval Result

```python
{
    "source": "employee_handbook.pdf",
    "text": "Professional training reimbursement...",
    "page": 2,
    "file_type": "pdf",
    "chunk_id": "generated-uuid",
    "chunk_index": 0,
    "word_count": 3,
    "chunking_strategy": "paragraph",
    "score": 1.0
}
```

These are illustrative records, not literal runtime outputs.

The retrieval engine adds a relevance score without discarding existing metadata.

## 8. Text Preprocessing Design Decisions

### Unicode Normalization

NFC normalization standardizes canonically equivalent Unicode sequences while avoiding broader compatibility transformations.

### Whitespace Normalization

Repeated whitespace is normalized while retaining line breaks and paragraph boundaries where supported by the extracted text.

### Control Character Handling

Unwanted Unicode control characters are removed. Tabs, newlines and carriage returns are retained for subsequent normalization.

Vertical tabs and form feeds are converted to newlines.

### Information Preservation

The cleaning rules preserve meaningful numerical values, punctuation, letter case and multilingual characters.

Source filenames, page numbers and file types remain unchanged.

### Known Limitations

The preprocessing module does not repair OCR errors, reconstruct complex tables or detect repeated headers and footers.

Whitespace normalization may remove meaningful indentation.

Removing embedded control characters may join adjacent words.

## 9. Document Chunking Design Decisions

### 9.1 Fixed-size Chunking

The document is split into whitespace-separated words.

Consecutive groups of up to the configured chunk size are returned.

The final chunk may contain fewer words than the maximum chunk size.

### 9.2 Overlapping Chunking

Consecutive chunks share a configurable number of words.

Step size is calculated as:

    step = chunk_size - overlap

Chunk size must be positive.

Overlap must be nonnegative and smaller than the chunk size.

Processing stops when the final word has been included, preventing unnecessary overlap-only trailing chunks.

### 9.3 Paragraph-aware Chunking

Paragraphs are identified using blank lines.

Consecutive paragraphs are grouped when their combined word count fits within the chunk size.

Oversized paragraphs are processed using overlapping word chunking.

Overlap is not applied automatically between all paragraph-aware chunks.

### 9.4 Deterministic Chunk Identifiers

UUID5 identifiers are generated using serialized values containing:

- Source filename
- Original page number
- Chunk index
- Chunk text

Identical identifying inputs produce identical identifiers.

Changed content generally produces different identifiers.

This supports reproducible future vector indexing.

The current design assumes unique filenames within the document collection.

A production implementation should use stable document identifiers and manage stale chunks when documents are updated.

### 9.5 Metadata Preservation

Original document metadata is copied into each chunk record.

The original document text is replaced with the corresponding chunk text in the new record.

Chunk-specific metadata is added without modifying the original document dictionary.

### 9.6 Configuration

| Parameter | Current Value |
|-----------|--------------|
| Chunk size | 20 words |
| Chunk overlap | 5 words |
| Chunking strategy | paragraph |
| Top-K results | 2 |

These values are development settings for the demonstration dataset.

Production configuration should be selected through retrieval evaluation and model-token-limit analysis.

## 10. Current Implemented Data Flow

```mermaid
flowchart TD
    A[TXT and PDF Files] --> B[Document Loader]
    B --> C[Text Extraction]
    C --> D[Text Preprocessing]
    D --> E[Cleaned Document Records]
    E --> F[Document Chunking]
    F --> G[Chunk IDs and Metadata]
    G --> H[Searchable Chunks]
    H --> I[Keyword Retrieval Engine]
    J[User Query] --> I
    I --> K[Ranked Chunks]
    K --> L[Command-line Interface]
```

The current dataset contains four physical files and produces six document records before chunking.

The generated chunk count depends on the chunking configuration.

## 11. Error Handling

The current implementation supports:

- Missing document directory handling
- Empty TXT file handling
- Empty PDF page handling
- Invalid PDF handling
- Password-protected PDF rejection
- Unsupported file type handling
- Invalid preprocessing input rejection
- Invalid chunk size rejection
- Invalid overlap rejection
- Unsupported chunking strategy rejection
- Empty chunk collection handling
- Empty and unmatched query handling
- Warning logging for supported file-loading exceptions

## 12. Automated Testing

The application uses Python unittest.

### Test Modules

| Module | Tests |
|--------|------:|
| tests/test_retrieval.py | 8 |
| tests/test_document_loader.py | 9 |
| tests/test_preprocessing.py | 15 |
| tests/test_chunking.py | 25 |
| Total | 57 |

### Chunking Test Coverage

| Category | Tests |
|----------|------:|
| Fixed-size chunking | 6 |
| Overlapping chunking | 6 |
| Paragraph-aware chunking | 5 |
| Deterministic UUID generation | 3 |
| Document metadata and validation | 4 |
| Processing and retrieval integration | 1 |
| Total | 25 |

The integration test verifies that document ingestion, preprocessing, chunk generation and keyword retrieval work together using the demonstration dataset.

### Local Testing Results

| Development Stage | Total | Passed | Failed |
|-------------------|------:|-------:|-------:|
| Day 1 | 8 | 8 | 0 |
| Day 2 | 17 | 17 | 0 |
| Day 3 | 32 | 32 | 0 |
| Day 4 | 57 | 57 | 0 |

Software testing does not replace retrieval quality evaluation or LLM answer evaluation.

## 13. Current Limitations

- Keyword-only retrieval
- English-oriented keyword tokenizer
- Word-based rather than token-based chunking
- No cross-page chunking
- No semantic chunking
- No optimized chunk configuration
- Potential overlapping-context redundancy
- No stale-chunk cleanup
- No advanced table extraction
- No OCR support
- No semantic embeddings
- No vector database integration
- No LLM answer generation
- Limited demonstration dataset

## 14. Planned Advanced RAG Architecture

The following diagram describes the planned architecture, not the current implementation.

```mermaid
flowchart TD
    A[Enterprise Documents] --> B[Document Ingestion]
    B --> C[Text Extraction]
    C --> D[Text Preprocessing]
    D --> E[Document Chunking]
    E --> F[BM25 Index]
    E --> G[Document Embedding Model]
    G --> H[Qdrant Vector Database]

    I[User Query] --> J[BM25 Retrieval]
    I --> K[Query Embedding]
    K --> L[Semantic Retrieval]

    F --> J
    H --> L

    J --> M[Hybrid Result Fusion]
    L --> M

    M --> N[Reranking]
    N --> O[Context Assembly]
    I --> P[LLM Answer Generation]
    O --> P

    P --> Q[Answer with Source Citations]

    N -. Retrieval Evaluation .-> R[Evaluation Pipeline]
    Q -. Answer Evaluation .-> R
```

## 15. Future Engineering Components

- Semantic embeddings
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

## 16. Architecture Status

Day 1: Completed baseline document retrieval.

Day 2: Completed TXT and PDF document ingestion with page-level metadata.

Day 3: Completed text preprocessing and document loader integration.

Day 4: Completed configurable document chunking, deterministic identifiers, metadata preservation and chunk-based keyword retrieval.

The current system retrieves supporting evidence but does not yet generate answers using an LLM.

Advanced RAG components will be implemented incrementally.

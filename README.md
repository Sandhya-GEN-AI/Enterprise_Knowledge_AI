
# Enterprise Knowledge AI

An enterprise document question-answering system being developed using Retrieval-Augmented Generation (RAG).

## Business Problem

Employees often spend considerable time searching through company policies, technical manuals and internal knowledge documents.

This project aims to simplify enterprise knowledge discovery through evidence-grounded question answering with traceable source references.

## Current Project Status

**Day 4 Completed: Document ingestion, text preprocessing, configurable document chunking and chunk-based keyword retrieval.**

## Implemented Features

### Document Ingestion

- TXT document ingestion
- PDF document ingestion
- Page-wise text extraction
- Source filename preservation
- PDF page number preservation
- File type identification
- Empty document and page handling
- Invalid document handling
- Unsupported file handling
- Warning logging

### Text Preprocessing

- Unicode NFC normalization
- Whitespace normalization
- Tab normalization
- Line ending normalization
- Unwanted control character removal
- Leading byte order mark removal
- Paragraph boundary preservation
- Currency and numerical information preservation
- Multilingual text preservation
- Input type validation
- Automatic preprocessing during document ingestion

### Document Chunking

- Fixed-size word chunking
- Overlapping word chunking
- Paragraph-aware chunking
- Configurable chunk size
- Configurable chunk overlap
- Oversized paragraph handling
- Deterministic UUID5 chunk identifiers
- Chunk index generation
- Chunk word count calculation
- Source metadata preservation
- Chunking strategy identification
- Empty input handling
- Invalid configuration validation
- Original document record preservation

### Information Retrieval

- Text tokenization
- Stop-word removal
- Keyword-overlap retrieval
- Chunk-based retrieval
- Relevance scoring
- Top-K ranking
- Chunk metadata preservation
- Empty and unmatched query handling
- Interactive command-line interface

### Software Engineering

- Modular application architecture
- Automated unit testing
- Integration testing
- Regression testing
- Dependency version management
- Technical documentation

## Planned Features

- DOCX document ingestion
- Semantic embeddings
- Qdrant vector database
- Semantic retrieval
- BM25 retrieval
- Hybrid search
- Reranking
- LLM-based answer generation
- Source citations
- RAG evaluation
- FastAPI backend
- Streamlit frontend
- Security and guardrails
- Docker deployment

## Technology Stack

| Technology | Purpose |
|------------|---------|
| Python 3.12 | Core application development |
| PyMuPDF | PDF creation and text extraction |
| pathlib | File and directory management |
| re | Regular expressions and text processing |
| unicodedata | Unicode normalization |
| uuid | Deterministic chunk identifiers |
| json | Structured identifier serialization |
| logging | Application warning logging |
| tempfile | Temporary testing resources |
| unittest | Automated testing |
| Conda | Environment management |
| Git and GitHub | Version control |

## Project Structure

    Enterprise_Knowledge_AI/
    |-- app/
    |   |-- __init__.py
    |   |-- chunking.py
    |   |-- document_loader.py
    |   |-- main.py
    |   |-- preprocessing.py
    |   |-- retrieval.py
    |-- data/
    |   |-- raw/
    |       |-- employee_handbook.pdf
    |       |-- leave_policy.txt
    |       |-- remote_work_policy.txt
    |       |-- security_policy.txt
    |-- docs/
    |   |-- architecture.md
    |-- scripts/
    |   |-- __init__.py
    |   |-- create_sample_pdf.py
    |-- tests/
    |   |-- __init__.py
    |   |-- test_chunking.py
    |   |-- test_document_loader.py
    |   |-- test_preprocessing.py
    |   |-- test_retrieval.py
    |-- .gitignore
    |-- LICENSE
    |-- README.md
    |-- requirements.txt

## Environment Setup

### Clone the Repository

    git clone https://github.com/Sandhya-GEN-AI/Enterprise_Knowledge_AI.git
    cd Enterprise_Knowledge_AI

### Create and Activate Environment

    conda create -n enterprise_ai python=3.12 -y
    conda activate enterprise_ai

### Install Dependencies

    python -m pip install -r requirements.txt

## Generate Sample PDF

    python -m scripts.create_sample_pdf

## Text Preprocessing Pipeline

1. Remove unwanted control characters.
2. Apply Unicode NFC normalization.
3. Normalize whitespace and line endings.
4. Return cleaned text.

Preprocessing is automatically applied to TXT and PDF content during document ingestion.

Original source files remain unchanged.

## Document Chunking Strategies

| Strategy | Description |
|----------|-------------|
| Fixed | Splits text into chunks using a maximum word count |
| Overlap | Preserves shared words between consecutive chunks |
| Paragraph | Groups complete paragraphs when possible and splits oversized paragraphs using overlap |

### Current Application Configuration

| Parameter | Value |
|-----------|-------|
| CHUNK_SIZE | 20 words |
| CHUNK_OVERLAP | 5 words |
| CHUNKING_STRATEGY | paragraph |
| TOP_K | 2 |

These development settings are intended for the small demonstration dataset and are not production-optimized.

For paragraph-aware chunking, overlap is applied when splitting oversized paragraphs.

### Overlapping Chunking Example

Input:

    one two three four five six seven eight

Chunk size: 4 words

Overlap: 2 words

Output:

    Chunk 1: one two three four
    Chunk 2: three four five six
    Chunk 3: five six seven eight

### Chunk Metadata

Each generated chunk contains:

| Field | Description |
|-------|-------------|
| source | Original document filename |
| text | Individual chunk content |
| page | Original PDF page number or None for TXT |
| file_type | Document format |
| chunk_id | Deterministic UUID5 identifier |
| chunk_index | Zero-based chunk position within the document record |
| word_count | Number of whitespace-separated words |
| chunking_strategy | Strategy used to generate the chunk |

Chunk IDs are generated from the source filename, page number, chunk index and chunk text.

Identical identifying inputs generate identical IDs.

## Run the Application

    python -m app.main

The application loads document records, generates chunks and accepts interactive queries.

## Example Query

    professional training

Expected source:

    employee_handbook.pdf

Expected page:

    2

Retrieved results include:

- Source filename
- PDF page number when available
- File type
- Chunk ID
- Chunk index
- Word count
- Chunking strategy
- Relevance score
- Retrieved text

The current retrieval score measures keyword overlap. It is not a calibrated confidence probability.

The application retrieves supporting evidence but does not yet generate answers using an LLM.

## Run Automated Tests

### Complete Test Suite

    python -m unittest discover -s tests -v

### Chunking Tests

    python -m unittest tests.test_chunking -v

### Preprocessing Tests

    python -m unittest tests.test_preprocessing -v

## Testing Results

| Development Stage | Total Tests | Passed | Failed |
|-------------------|------------:|-------:|-------:|
| Day 1 | 8 | 8 | 0 |
| Day 2 | 17 | 17 | 0 |
| Day 3 | 32 | 32 | 0 |
| Day 4 | 57 | 57 | 0 |

### Current Test Distribution

| Test Module | Tests |
|-------------|------:|
| test_retrieval.py | 8 |
| test_document_loader.py | 9 |
| test_preprocessing.py | 15 |
| test_chunking.py | 25 |
| Total | 57 |

The tests cover document ingestion, preprocessing, chunking algorithms, deterministic identifiers, metadata preservation, input validation and retrieval integration.

Passing software tests does not establish retrieval or LLM answer accuracy.

## Dataset

The project uses fictional company policies created for educational and demonstration purposes.

| Document | Type | Document Records |
|----------|------|-----------------:|
| leave_policy.txt | TXT | 1 |
| remote_work_policy.txt | TXT | 1 |
| security_policy.txt | TXT | 1 |
| employee_handbook.pdf | PDF | 3 |
| Total | | 6 |

Document records are converted into searchable chunks.

The number of chunks depends on document content and chunking configuration.

No confidential company documents are required.

## Architecture

See [System Architecture](docs/architecture.md) for the implemented and planned architecture diagrams.

## Development Progress

- [x] Day 1 - Baseline document retrieval
- [x] Day 2 - PDF ingestion and page-level metadata
- [x] Day 3 - Text preprocessing
- [x] Day 4 - Document chunking
- [ ] Day 5 - Semantic embeddings
- [ ] Day 6 - Vector database integration
- [ ] Day 7 - Semantic retrieval
- [ ] Day 8 - BM25 retrieval
- [ ] Day 9 - Hybrid search
- [ ] Day 10 - Reranking
- [ ] Day 11 - LLM generation and citations
- [ ] Day 12 - RAG evaluation
- [ ] Day 13 - FastAPI backend
- [ ] Day 14 - Streamlit, guardrails and testing
- [ ] Day 15 - Deployment and documentation

## Current Limitations

- Keyword-based retrieval only
- English-oriented keyword tokenization
- No semantic retrieval
- Word-based rather than model-token-based chunking
- No cross-page chunking
- No semantic chunking
- Chunk size and overlap are not experimentally optimized
- Overlapping chunks may contain redundant information
- Chunk identifiers assume unique source filenames within the collection
- Updated documents require future stale-chunk cleanup
- No OCR for scanned PDF documents
- No advanced table extraction
- No repeated header and footer detection
- Whitespace normalization may affect meaningful indentation
- No LLM-based answer generation
- Limited sample dataset
- Not production-ready

## License

The repository includes an MIT license.

PyMuPDF is separately licensed under AGPL or commercial licensing terms. Applicable dependency licensing obligations must be reviewed before distribution or commercial use.

See the [LICENSE](LICENSE) file for repository license details.

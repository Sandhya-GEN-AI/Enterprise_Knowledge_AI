
# Enterprise Knowledge AI

An enterprise document question-answering system being developed using Retrieval-Augmented Generation (RAG).

## Business Problem

Employees often spend considerable time searching through company policies, technical manuals and internal knowledge documents.

This project aims to simplify enterprise knowledge discovery through evidence-grounded question answering.

## Current Project Status

**Day 3 Completed: Multi-format document ingestion, text preprocessing and page-aware keyword retrieval.**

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

### Information Retrieval

- Text tokenization
- Stop-word removal
- Keyword-overlap retrieval
- Relevance scoring
- Top-K document ranking
- Metadata preservation
- Empty and unmatched query handling
- Command-line interface

### Software Engineering

- Modular application architecture
- Automated unit testing
- Integration testing
- Regression testing
- Dependency version management
- Technical documentation

## Planned Features

- DOCX document ingestion
- Document chunking
- Semantic embeddings
- Qdrant vector database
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
| logging | Application warning logging |
| tempfile | Temporary testing resources |
| unittest | Automated testing |
| Conda | Environment management |
| Git and GitHub | Version control |

## Project Structure

    Enterprise_Knowledge_AI/
    |-- app/
    |   |-- __init__.py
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

The preprocessing module applies the following operations:

1. Remove unwanted control characters.
2. Apply Unicode NFC normalization.
3. Normalize whitespace and line endings.
4. Return cleaned text.

Preprocessing is automatically applied to extracted TXT and PDF content during document ingestion.

The original source documents remain unchanged.

### Preprocessing Example

Input:

    Employee\x00    benefits\tpolicy.

    Training    reimbursement: INR 15000.

Output:

    Employee benefits policy.

    Training reimbursement: INR 15000.

Meaningful punctuation, numbers and paragraph boundaries are preserved by the implemented cleaning rules.

## Run the Application

    python -m app.main

## Example Query

    professional training

Expected top result:

    Source: employee_handbook.pdf
    Page: 2
    File type: pdf
    Score: 1.00

    Content:
    Professional Training
    Employees can claim up to INR 15000 per year
    for approved professional training.
    Training reimbursement requires manager approval.

The current application retrieves supporting evidence using keyword matching.

The relevance score represents keyword overlap and is not a calibrated confidence probability.

LLM-based answer generation will be implemented in later development stages.

## Run Automated Tests

### Run Complete Test Suite

    python -m unittest discover -s tests -v

### Run Preprocessing Tests

    python -m unittest tests.test_preprocessing -v

## Testing Results

| Development Stage | Total Tests | Passed | Failed |
|-------------------|------------:|-------:|-------:|
| Day 1 | 8 | 8 | 0 |
| Day 2 | 17 | 17 | 0 |
| Day 3 | 32 | 32 | 0 |

### Current Test Distribution

| Test Module | Tests |
|-------------|------:|
| test_retrieval.py | 8 |
| test_document_loader.py | 9 |
| test_preprocessing.py | 15 |
| Total | 32 |

The test suite covers document ingestion, text preprocessing, metadata preservation, retrieval and integration behaviour.

## Dataset

The project uses fictional company policies created for educational and demonstration purposes.

| Document | Type | Searchable Records |
|----------|------|-------------------:|
| leave_policy.txt | TXT | 1 |
| remote_work_policy.txt | TXT | 1 |
| security_policy.txt | TXT | 1 |
| employee_handbook.pdf | PDF | 3 |
| Total | | 6 |

No confidential company documents are required.

## Architecture

See [System Architecture](docs/architecture.md) for the implemented and planned architecture diagrams.

## Development Progress

- [x] Day 1 - Baseline document retrieval
- [x] Day 2 - PDF ingestion and page-level metadata
- [x] Day 3 - Text preprocessing
- [ ] Day 4 - Document chunking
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
- No dedicated chunking strategy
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

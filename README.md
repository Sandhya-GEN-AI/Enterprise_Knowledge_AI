
# Enterprise Knowledge AI

An enterprise document question-answering system being developed using Retrieval-Augmented Generation (RAG).

## Business Problem

Employees often spend considerable time searching through company policies, technical manuals and internal knowledge documents.

This project aims to simplify enterprise knowledge discovery through evidence-grounded question answering.

## Current Project Status

**Day 2 Completed: Multi-format document ingestion and page-aware keyword retrieval.**

## Implemented Features

- TXT document ingestion
- PDF document ingestion
- Page-wise text extraction
- Source metadata extraction
- PDF page number preservation
- File type identification
- Text tokenization
- Stop-word removal
- Keyword-overlap retrieval
- Relevance scoring
- Top-K document ranking
- Command-line interface
- Empty document and page handling
- Invalid document handling
- Unsupported file handling
- Warning logging
- Automated testing

## Planned Features

- DOCX document ingestion
- Advanced text preprocessing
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
| logging | Application warning logging |
| unittest | Automated testing |
| Conda | Environment management |
| Git and GitHub | Version control |

## Project Structure

    Enterprise_Knowledge_AI/
    |-- app/
    |   |-- __init__.py
    |   |-- document_loader.py
    |   |-- main.py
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

The current application retrieves supporting evidence using keyword matching. LLM-based answer generation will be implemented in later development stages.

## Run Automated Tests

    python -m unittest discover -s tests -v

## Testing Results

| Development Stage | Total Tests | Passed | Failed |
|-------------------|------------:|-------:|-------:|
| Day 1 | 8 | 8 | 0 |
| Day 2 | 17 | 17 | 0 |

The tests were executed successfully in the local development environment.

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
- [ ] Day 3 - Text preprocessing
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
- No semantic retrieval
- No dedicated chunking strategy
- No OCR for scanned PDF documents
- No advanced table extraction
- No LLM-based answer generation
- Limited sample dataset
- Not production-ready

## License

The repository includes an MIT license.

PyMuPDF is separately licensed under AGPL or commercial licensing terms. Applicable dependency licensing obligations must be reviewed before distribution or commercial use.

See the [LICENSE](LICENSE) file for repository license details.

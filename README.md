# Enterprise Knowledge AI

An enterprise document question-answering system
being developed using Retrieval-Augmented
Generation (RAG).

## Business Problem

Employees often spend considerable time searching
through company policies, technical manuals and
internal knowledge documents.

This project aims to simplify enterprise knowledge
discovery through evidence-grounded question
answering.

## Current Project Status

Day 1: Baseline document retrieval implemented.

## Implemented Features

- Text document ingestion
- Source metadata extraction
- Text tokenization
- Stop-word removal
- Keyword-overlap retrieval
- Relevance scoring
- Top-K document ranking
- Command-line interface
- Automated testing
- Handling empty and unmatched queries

## Planned Features

- PDF and DOCX document ingestion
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
- Docker deployment

## Technology Stack

- Python 3.12
- Python standard library
- Conda
- Git and GitHub
- unittest

## Project Structure

    Enterprise_Knowledge_AI/
    |-- app/
    |   |-- __init__.py
    |   |-- main.py
    |   |-- retrieval.py
    |-- data/
    |   |-- raw/
    |-- docs/
    |   |-- architecture.md
    |-- tests/
    |   |-- __init__.py
    |   |-- test_retrieval.py
    |-- .gitignore
    |-- LICENSE
    |-- README.md
    |-- requirements.txt

## Environment Setup

    conda create -n enterprise_ai python=3.12 -y
    conda activate enterprise_ai
    python -m pip install -r requirements.txt

## Run the Application

    python -m app.main

## Run Automated Tests

    python -m unittest discover -s tests -v

## Testing Results

Day 1:
- Total automated tests: 8
- Passed: 8
- Failed: 0

## Dataset

The project uses fictional company policies
created for educational and demonstration purposes.

## Current Limitations

- Keyword-based retrieval only
- No semantic understanding
- No LLM-based answer generation
- Limited sample dataset
- Not production-ready

## License

MIT License


# Enterprise Knowledge AI

An enterprise document question-answering system
being developed using Retrieval-Augmented
Generation (RAG).

## Business Problem

Employees often spend considerable time searching
through company policies, technical manuals and
internal knowledge documents.

This project aims to simplify enterprise knowledge
discovery through evidence-grounded question
answering.

## Current Project Status

Day 2: Multi-format document ingestion and
page-aware keyword retrieval implemented.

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
- Docker deployment

## Technology Stack

- Python 3.12
- PyMuPDF
- Python standard library
- Conda
- Git and GitHub
- unittest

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

    conda create -n enterprise_ai python=3.12 -y
    conda activate enterprise_ai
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

## Run Automated Tests

    python -m unittest discover -s tests -v

## Testing Results

| Development Stage | Total Tests | Passed | Failed |
|-------------------|-------------|--------|--------|
| Day 1             | 8           | 8      | 0      |
| Day 2             | 17          | 17     | 0      |

## Dataset

The project uses fictional company policies
created for educational and demonstration purposes.

The current dataset contains three TXT files
and one three-page PDF document.

These files produce six searchable document records.

## Architecture

See [System Architecture](docs/architecture.md)
for current and planned architecture diagrams.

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

The project includes an MIT license.

PyMuPDF is separately licensed under AGPL
or commercial licensing terms. Applicable
dependency licensing obligations must be
reviewed before distribution or commercial use.

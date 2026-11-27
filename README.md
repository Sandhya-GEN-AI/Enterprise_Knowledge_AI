# Enterprise_Knowledge_AI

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
- No LLM-based answer generations
- Limited sample dataset
- Not production-ready

## License

MIT License
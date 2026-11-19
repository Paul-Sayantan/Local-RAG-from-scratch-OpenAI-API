# RAG Learning Project

A Retrieval-Augmented Generation (RAG) application built from scratch using Python. This project demonstrates the fundamental stages of a RAG pipeline, from document ingestion to generating answers using retrieved context.

## Pipeline

1. **Document Ingestion** – Extract text from PDF documents using PyPDF.
2. **Chunking** – Split documents into smaller chunks with configurable overlap.
3. **Embeddings** – Generate vector embeddings using Sentence Transformers.
4. **Similarity** – Calculate cosine similarity between embeddings.
5. **Retrieval** – Retrieve the most relevant chunks based on a user query.
6. **Context Building** – Combine retrieved chunks with source metadata.
7. **Generation** – Generate answers using OpenAI.
8. **Persistence** – Save and load embeddings using Pickle.

## Tech Stack

- Python
- PyPDF
- Sentence Transformers (`all-MiniLM-L6-v2`)
- NumPy
- Scikit-learn
- OpenAI API
- Pickle

## Setup

Clone the repository:

```bash
git clone https://github.com/YOUR_USERNAME/rag-learning.git
cd rag-learning
```

Create a virtual environment:

```bash
python -m venv .venv
```

Activate it on Windows:

```powershell
.venv\Scripts\Activate.ps1
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Configure your OpenAI API key using an environment variable:

```powershell
$env:OPENAI_API_KEY="your-api-key"
```

Place your PDF document inside the `documents/` directory.

## Usage

Run the ingestion and embedding pipeline:

```bash
python src/ingestion.py
```

Run the RAG application:

```bash
python src/next.py
```

## Project Structure

```text
rag-learning/
├── documents/
├── src/
│   ├── ingestion.py
│   └── next.py
├── requirements.txt
├── .gitignore
└── README.md
```

## Learning Objectives

- Understand the fundamentals of RAG.
- Implement document chunking and embedding generation.
- Perform semantic similarity search.
- Build context from retrieved documents.
- Generate context-grounded answers using an LLM.
- Persist embeddings to avoid unnecessary recomputation.

## Future Improvements

- Query-aware retrieval
- Improved chunking strategies
- Vector database integration
- Retrieval evaluation
- FastAPI interface
- RAG hallucination prevention


# Multi-PDF ChatApp AI Agent

A local AI-powered application that allows users to upload
multiple PDF documents, ask questions, compare documents,
and generate summaries.

## Features

- Upload multiple PDF files
- Extract text from PDFs
- Split text into chunks
- Generate local embeddings
- Perform semantic similarity search
- Answer questions using RAG
- Display source document and page references
- Maintain conversation history
- Summarize uploaded documents
- Compare multiple documents
- Tool-calling AI agent

## Tech Stack

- Python
- Streamlit
- Ollama
- Qwen 2.5
- Nomic Embed Text
- PyPDF
- Python-based vector similarity search

## Architecture

PDF Upload
    |
    v
PDF Text Extraction
    |
    v
Text Chunking
    |
    v
Embedding Generation
    |
    v
Vector Store
    |
    v
Similarity Search
    |
    v
Relevant Context
    |
    v
Local LLM
    |
    v
Answer with Sources

## Installation

Install Ollama and download the models:

    ollama pull qwen2.5:3b
    ollama pull nomic-embed-text

Install Python dependencies:

    uv sync

Run the application:

    uv run streamlit run app.py

## Note

The application uses local models through Ollama.
No paid LLM API is required.
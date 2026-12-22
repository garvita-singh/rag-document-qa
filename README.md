# RAG-Powered Document Q&A API

An AI-powered Document Question Answering application built using Python, FastAPI, ChromaDB and Google's Gemini API.

The application allows users to upload text documents and ask natural-language questions. It retrieves relevant document chunks using semantic search and generates context-based answers using a Large Language Model.

## Overview

This project demonstrates the implementation of a basic Retrieval-Augmented Generation (RAG) pipeline, combining document processing, vector search and LLM-based answer generation.

## Features

- Document upload through REST APIs.
- Text extraction and document chunking.
- Configurable chunk size and overlap.
- Automatic embedding generation using ChromaDB's embedding function.
- Semantic similarity search.
- Context-based answer generation using Gemini API.
- Prompt instructions to reduce unsupported answers.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| FastAPI | Backend API development |
| ChromaDB | Vector storage and semantic search |
| Gemini API | LLM-based answer generation |


## Project Structure

```text
rag-document-qa/
│
├── main.py                 # FastAPI application
├── ingest.py               # Document ingestion script
├── rag.py                  # RAG pipeline and retrieval logic
├── documents/
│   └── test.txt            # Sample text document
│
├── README.md
├── requirements.txt
├── .env.example
└── .gitignore
```

## How It Works

The application follows a simple RAG workflow:

1. **Document Ingestion:** Text documents are read and processed.
2. **Text Chunking:** Documents are divided into smaller chunks with configurable overlap.
3. **Embedding & Storage:** ChromaDB automatically generates embeddings and stores document chunks.
4. **Retrieval:** User questions are converted into semantic searches to retrieve relevant chunks.
5. **Answer Generation:** Retrieved context is passed to Gemini, which generates an answer based on the provided information.

## Installation & Setup

### 1. Clone the repository

```bash
git clone https://github.com/garvita-singh/rag-document-qa.git
cd rag-document-qa
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

Activate it:

**Windows:**
```bash
venv\Scripts\activate
```

**Mac/Linux:**
```bash
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure the Gemini API key

Create a `.env` file in the project root:

```env
GEMINI_API_KEY=your_actual_api_key
```

Get your API key from [Google AI Studio](https://aistudio.google.com/apikey).

Never share or upload your `.env` file.

### 5. Run the application

```bash
uvicorn main:app --reload
```

The API will be available at:

`http://127.0.0.1:8000`

### 6. Explore API documentation

Open the interactive Swagger documentation:

`http://127.0.0.1:8000/docs`

## API Endpoints

| Endpoint | Method | Description |
|---|---|---|
| `/upload` | POST | Upload and index a document |
| `/ask` | POST | Ask a question about indexed documents |

### Upload Document

Send a POST request to `/upload` with a text file using multipart form data.

### Ask a Question

Send a POST request to `/ask` with JSON:

```json
{
  "question": "What information is available in the document?"
}
```

The API returns the question and generated answer.

## Current Implementation Notes

- The current ChromaDB client uses in-memory storage. Indexed documents are not retained after the application process stops.
- The API supports UTF-8 text uploads in its current implementation.
- The ingestion script processes `.txt` files from the local `documents` directory.
- The Gemini API is used for answer generation, while ChromaDB handles automatic embedding and semantic retrieval.

## Future Improvements

- Persistent vector database storage.
- Support for PDF and DOCX documents.
- Improved document validation and error handling.
- Better handling of duplicate document uploads.
- Retrieval evaluation and response quality testing.

## Author

**Garvita Singh**

MCA – Artificial Intelligence & Data Science

- GitHub: [garvita-singh](https://github.com/garvita-singh)
- LinkedIn: [Garvita Singh](https://linkedin.com/in/garvita-singh-it)
- Email: garvita.xingh@gmail.com

---

*Built as a practical exploration of Retrieval-Augmented Generation and LLM-powered applications.*

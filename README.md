# RAG Demo

A simple Retrieval-Augmented Generation (RAG) application that allows you to query PDF documents using natural language. This project uses FastAPI, Qdrant vector database, and OpenAI to provide intelligent document search and question-answering capabilities.

## Features

- PDF document indexing and vectorization
- Asynchronous query processing using Redis Queue (RQ)
- RESTful API for querying documents
- Semantic search using OpenAI embeddings
- AI-powered answers based on retrieved context

## Architecture

- **FastAPI Server**: REST API for handling queries
- **Qdrant**: Vector database for storing document embeddings
- **Valkey/Redis**: Job queue for asynchronous processing
- **RQ Worker**: Background worker for processing queries
- **OpenAI**: Embeddings and chat completions

## Prerequisites

- Python 3.10+
- Docker and Docker Compose
- OpenAI API key

## Setup

1. **Clone the repository** (if applicable)

2. **Create a virtual environment**:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

4. **Set up environment variables**:
   Create a `.env` file in the root directory with your OpenAI API key:
   ```
   OPENAI_API_KEY=your_api_key_here
   ```

5. **Start the services** (Qdrant and Valkey):
   ```bash
   docker-compose up -d
   ```

6. **Index documents**:
   Place your PDF files in the `data/` directory and run:
   ```bash
   python indexing/indexing.py
   ```

## Usage

1. **Start the RQ worker** (in a separate terminal):
   ```bash
   python queues/worker.py
   ```

2. **Start the FastAPI server**:
   ```bash
   python main.py
   ```

3. **Query the API**:
   - **Submit a query**:
     ```bash
     curl -X POST "http://localhost:8000/chat?query=your question here"
     ```
     This returns a `job_id`.

   - **Get the result**:
     ```bash
     curl "http://localhost:8000/chat/{job_id}"
     ```

## API Endpoints

- `GET /`: Welcome message
- `GET /health`: Health check endpoint
- `POST /chat?query={query}`: Submit a query (returns job_id)
- `GET /chat/{job_id}`: Get the result of a query

## Project Structure

```
rag-demo/
├── client/           # Redis Queue client
├── data/             # PDF documents to index
├── indexing/         # Document indexing pipeline
├── queues/           # RQ worker for processing queries
├── retrievar/        # Retriever module (standalone script)
├── server.py         # FastAPI application
├── main.py           # Server entry point
├── docker-compose.yml # Docker services configuration
└── requirements.txt  # Python dependencies
```

## Services

The application uses the following services (managed via Docker Compose):

- **Qdrant**: Vector database (port 6333)
- **Valkey**: Redis-compatible in-memory store (port 6379)


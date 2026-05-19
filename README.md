# AskMama RAG API

FastAPI service for answering baby-care questions with a local RAG pipeline.

## Setup

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
```

Edit `.env` and set your own `OPENAI_API_KEY`.

## Build The Vector Store

```bash
python -m app.ingest
```

This reads documents from `data/` and writes a local Chroma store under
`storage/`. The generated `storage/` directory is ignored by Git.

## Run

```bash
uvicorn app.main:app --reload --port 8000
```

Health check:

```bash
curl http://localhost:8000/health
```

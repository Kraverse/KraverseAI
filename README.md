# KraVerse AI

Personal AI-powered portfolio and knowledge assistant for Kartik Katke.

## Architecture

```text
Portfolio chat
    -> FastAPI backend
    -> verified knowledge / RAG retrieval
    -> LLM provider
       |-- Online: Groq API (openai/gpt-oss-120b)
       `-- Local: Ollama (llama3.2:3b)
```

The online Groq integration uses the same model as MedRAG-X. Ollama remains available for local chat and embeddings.

## API

- `GET /` — service status and links
- `GET /health` — backend health and configured online provider
- `GET /health/ollama` — checks the local Ollama service
- `GET /docs` — interactive FastAPI documentation
- `POST /chat` — local Ollama + SQLite RAG, with Groq fallback
- `POST /chat/online` — verified keyword-retrieved knowledge + Groq LLM

Example request:

```json
{"message":"What is HelpDesk AI?"}
```

## Local backend

```bash
cd backend
python -m venv .venv
# Windows PowerShell
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
ollama pull llama3.2:3b
ollama pull nomic-embed-text
uvicorn app.main:app --reload
```

For local project indexing, use `scripts/ingest.py` with a local project directory. The selected repository map is in `knowledge/projects.json`.

## Online Groq configuration

Set these environment variables on the backend deployment (never commit the key):

```text
KRAVERSE_LLM_PROVIDER=groq
KRAVERSE_LLM_API_KEY=your_groq_api_key
KRAVERSE_LLM_MODEL=openai/gpt-oss-120b
KRAVERSE_LLM_BASE_URL=https://api.groq.com/openai/v1
```

Get a key from https://console.groq.com/keys. The API key stays on the backend and is never exposed to the frontend.

## Knowledge

Approved profile and project facts live under `knowledge/`. Keep these factual and update them when verified information changes. Do not add secrets or private repository contents.

## Deployment

The FastAPI backend is configured for Render with:

```text
Build:  pip install -r backend/requirements.txt
Start: uvicorn backend.app.main:app --host 0.0.0.0 --port $PORT
```

Live backend: https://kraverse-ai-api.onrender.com

After adding the Groq key and configuration to the Render service environment, redeploy the backend. The frontend does not need the Groq key or any change to its API contract.

## Status

Core backend, local RAG, Groq online provider support, verified personal knowledge, and portfolio chat integration are implemented. Live online answering requires a valid Groq API key in the Render environment and the portfolio to point to the live backend.

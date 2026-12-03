# KraVerse AI

Personal AI-powered portfolio and knowledge assistant for Kartik Katke.

## Architecture
Portfolio chat -> FastAPI backend -> verified knowledge retrieval -> LLM provider.
- Online: Groq API (OpenAI-compatible endpoint; configured model in backend environment).
- Local: Ollama chat and embeddings; local SQLite RAG.

## API
- `GET /` — service status
- `GET /health` — backend/provider health
- `GET /health/ollama` — local Ollama health
- `GET /knowledge/status` — safe counts for searchable knowledge and verified updates
- `GET /docs` — interactive API documentation
- `POST /chat` — local Ollama + SQLite RAG, with Groq fallback
- `POST /chat/online` — online Groq with verified knowledge retrieval

## Knowledge lifecycle
Baseline facts live in `knowledge/profile.md`, `knowledge/projects.md`, and `knowledge/experience.md`. Verified milestones are appended to `knowledge/updates.jsonl` with category, source, evidence and timestamp. See [knowledge/README.md](knowledge/README.md) and [backend/README.md](backend/README.md).

The online retriever reloads Markdown and verified JSONL records on every request. Once an update is reviewed, committed and deployed, it becomes searchable without model fine-tuning or a server restart. Only explicitly verified records with provenance are retrieved. This is a user-approved workflow, not automatic collection from private accounts.

## Local setup
```bash
cd backend
python -m venv .venv
# Windows PowerShell: .\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
pip install pytest
ollama pull llama3.2:3b
ollama pull nomic-embed-text
uvicorn app.main:app --reload
```

## Groq deployment configuration
Set backend environment variables in Render; never commit the key:
```text
KRAVERSE_LLM_PROVIDER=groq
KRAVERSE_LLM_API_KEY=<your key>
KRAVERSE_LLM_MODEL=openai/gpt-oss-120b
KRAVERSE_LLM_BASE_URL=https://api.groq.com/openai/v1
```

Render build: `pip install -r backend/requirements.txt`
Render start: `uvicorn backend.app.main:app --host 0.0.0.0 --port $PORT`

Live backend: https://kraverse-ai-api.onrender.com

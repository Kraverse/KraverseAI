# KraVerse AI backend

## Local/offline

Uses Ollama for chat and embeddings and SQLite for the local RAG store.

1. Install Python 3.11+ and Ollama.
2. Pull models:

```bash
ollama pull llama3.2:3b
ollama pull nomic-embed-text
```

3. Install dependencies:

```bash
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

4. Start the API:

```bash
uvicorn app.main:app --reload
```

5. Index a project:

```bash
python scripts/ingest.py C:\path\to\project
```

6. POST questions to `/chat`.

## Online Groq provider

The hosted backend uses Groq's OpenAI-compatible Chat Completions API with the same model used by MedRAG-X: `openai/gpt-oss-120b`.

Set these variables in the backend environment (Render for the deployed API):

```text
KRAVERSE_LLM_PROVIDER=groq
KRAVERSE_LLM_API_KEY=your_groq_api_key
KRAVERSE_LLM_MODEL=openai/gpt-oss-120b
KRAVERSE_LLM_BASE_URL=https://api.groq.com/openai/v1
```

Create a key at https://console.groq.com/keys. Keep it secret and never commit it. The key stays on the backend; it is never sent to the portfolio frontend.

POST questions to `/chat/online`. The `/chat` route first attempts local Ollama + semantic SQLite retrieval and falls back to Groq if local Ollama is unavailable and the Groq key is configured.

Never index `.env` files, credentials, secrets, or private repository contents.

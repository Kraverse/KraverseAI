# KraVerse AI backend

## Verified knowledge updates
From the repository root, run this append-only CLI:

```powershell
cd backend
python scripts/add_knowledge.py --title "Completed project milestone" --category achievement --content "What changed, with measurable facts only." --source "user-confirmed" --evidence "GitHub commit URL, test report URL, or exact user confirmation" --verified
```

Categories: project, achievement, skill, learning, experience, preference, general. The command requires explicit `--verified`, a source and evidence reference. It rejects likely credential strings. Review `knowledge/updates.jsonl` before committing. The online retriever only uses records with status `verified` and all provenance fields.

## Local project source indexing
`python scripts/ingest.py <project-directory>` indexes selected local source files into SQLite using Ollama embeddings. This is separate from the personal facts knowledge base.

## Runtime
Run from the repository root:
`uvicorn backend.app.main:app --host 0.0.0.0 --port $PORT`

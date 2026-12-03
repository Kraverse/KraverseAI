# KraVerse knowledge lifecycle

## Sources of truth
- `profile.md`, `projects.md`, and `experience.md`: curated baseline facts.
- `updates.jsonl`: append-only, provenance-backed updates. Only records with status `verified`, a source, evidence, title and content are eligible for retrieval.

## Add a verified update
From the repository root:

```powershell
cd backend
python scripts/add_knowledge.py --title "Completed project milestone" --category achievement --content "Describe exactly what was completed and how it was verified." --source "user-confirmed" --evidence "GitHub commit URL, test report URL, certificate or exact confirmation" --verified
```

Allowed categories: project, achievement, skill, learning, experience, preference, general.

Use a source and evidence reference for every record. For a personal milestone without a public artifact, use `--source "user-confirmed"` and describe the exact confirmation in `--evidence`. Never label an aspiration or untested claim as verified. Do not include secrets, credentials, private data or confidential employer/customer information.

The script appends a JSONL record; it never silently overwrites history. Review the new line, then commit `knowledge/updates.jsonl`. The online retriever reads Markdown and verified JSONL updates from disk on every request, so no model retraining or server restart is needed after deployment. Local SQLite RAG is separate; run `python scripts/ingest.py <project-directory>` when intentionally refreshing that local project-code index.

## Status endpoint
`GET /knowledge/status` reports Markdown document count, verified update count and latest update timestamp. It does not expose contents.

## Important limitation
This is a user-approved update workflow, not silent surveillance or automatic ingestion of every external account/chat. A fact enters trusted knowledge only after it is checked and explicitly recorded. GitHub commits are evidence of repository changes, not automatically proof of Kartik's personal contribution; review before recording achievements.

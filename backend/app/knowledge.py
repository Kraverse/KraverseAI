from __future__ import annotations

import json
import re
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[2]
KNOWLEDGE_DIR = ROOT / "knowledge"
UPDATES_FILE = KNOWLEDGE_DIR / "updates.jsonl"
STOPWORDS = {
    "about", "after", "again", "also", "and", "are", "been", "being", "can",
    "could", "did", "does", "for", "from", "had", "has", "have", "how",
    "into", "its", "just", "more", "most", "not", "our", "please", "tell",
    "that", "the", "their", "them", "there", "these", "this", "those",
    "through", "was", "were", "what", "when", "where", "which", "who",
    "why", "will", "with", "would", "you", "your",
}


def _terms(text: str) -> set[str]:
    return {
        term for term in re.findall(r"[a-z0-9][a-z0-9+#.-]*", text.lower())
        if len(term) > 1 and term not in STOPWORDS
    }


def _chunks(text: str, size: int = 900) -> list[str]:
    paragraphs = [p.strip() for p in re.split(r"\n\s*\n", text) if p.strip()]
    chunks: list[str] = []
    current = ""
    for paragraph in paragraphs:
        if len(paragraph) > size:
            if current:
                chunks.append(current)
                current = ""
            words = paragraph.split()
            part = ""
            for word in words:
                if part and len(part) + len(word) + 1 > size:
                    chunks.append(part)
                    part = word
                else:
                    part = f"{part} {word}".strip()
            if part:
                current = part
        elif len(current) + len(paragraph) + 2 <= size:
            current = f"{current}\n\n{paragraph}".strip()
        else:
            if current:
                chunks.append(current)
            current = paragraph
    if current:
        chunks.append(current)
    return chunks


def _verified_updates() -> list[dict[str, str]]:
    if not UPDATES_FILE.is_file():
        return []
    records: list[dict[str, str]] = []
    for line_number, line in enumerate(UPDATES_FILE.read_text(encoding="utf-8").splitlines(), 1):
        if not line.strip():
            continue
        try:
            item = json.loads(line)
        except json.JSONDecodeError:
            continue
        if (
            item.get("status") == "verified"
            and item.get("source")
            and item.get("evidence")
            and item.get("content")
            and item.get("title")
        ):
            body = (
                f"# {item['title']}\n"
                f"Category: {item.get('category', 'general')}\n"
                f"Recorded: {item.get('recorded_at', 'unknown')}\n"
                f"Source: {item['source']}\n"
                f"Evidence: {item['evidence']}\n\n"
                f"{item['content']}"
            )
            records.append({
                "source": f"knowledge/updates.jsonl#{item.get('id', line_number)}",
                "content": body,
            })
    return records


def load_documents() -> list[dict[str, str]]:
    documents: list[dict[str, str]] = []
    if KNOWLEDGE_DIR.is_dir():
        for path in sorted(KNOWLEDGE_DIR.glob("*.md")):
            if path.name.lower() == "readme.md":
                continue
            try:
                content = path.read_text(encoding="utf-8").strip()
            except OSError:
                continue
            if content:
                documents.append({"source": str(path.relative_to(ROOT)) if path.is_relative_to(ROOT) else path.name, "content": content})
    documents.extend(_verified_updates())
    return documents


def retrieve(query: str, limit: int = 5) -> list[dict[str, str]]:
    query_terms = _terms(query)
    if not query_terms:
        return []
    results: list[dict[str, Any]] = []
    for document in load_documents():
        for chunk in _chunks(document["content"]):
            overlap = query_terms & _terms(chunk)
            if not overlap:
                continue
            score = len(overlap) + (
                2 if len(query_terms) > 1 and len(overlap) / len(query_terms) >= 0.5 else 0
            )
            results.append({"source": document["source"], "content": chunk, "score": score})
    results.sort(key=lambda item: (int(item["score"]), len(str(item["content"]))), reverse=True)
    return [
        {"source": str(item["source"]), "content": str(item["content"])}
        for item in results[:max(1, min(limit, 20))]
    ]


def knowledge_status() -> dict[str, Any]:
    documents = load_documents()
    updates = _verified_updates()
    timestamps = []
    for item in updates:
        match = re.search(r"Recorded: ([^\n]+)", item["content"])
        if match:
            timestamps.append(match.group(1))
    return {
        "status": "ok",
        "markdown_documents": sum(1 for item in documents if item["source"].endswith(".md")),
        "verified_updates": len(updates),
        "latest_verified_update": max(timestamps) if timestamps else None,
        "refresh": "loaded from disk on every request; no restart required",
    }

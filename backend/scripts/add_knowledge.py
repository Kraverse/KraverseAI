from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
from datetime import datetime, timezone
from pathlib import Path

BACKEND = Path(__file__).resolve().parents[1]
ROOT = BACKEND.parent
sys.path.insert(0, str(BACKEND))

CATEGORIES = {"project", "achievement", "skill", "learning", "experience", "preference", "general"}
SECRET_PATTERNS = [
    re.compile(r"(?i)(api[_ -]?key|secret|password|access[_ -]?token)\s*[:=]\s*\S+"),
    re.compile(r"(?i)gh[pousr]_[A-Za-z0-9]{20,}"),
    re.compile(r"(?i)sk-[A-Za-z0-9_-]{20,}"),
]


def add_update(title: str, content: str, category: str, source: str, evidence: str, verified: bool) -> str:
    if category not in CATEGORIES:
        raise ValueError(f"category must be one of: {', '.join(sorted(CATEGORIES))}")
    if not verified:
        raise ValueError("Only verified facts can be added. Verify the fact and pass --verified.")
    if not source.strip() or not evidence.strip():
        raise ValueError("Both --source and --evidence are required for provenance.")
    if len(title.strip()) < 3 or len(content.strip()) < 10:
        raise ValueError("Provide a meaningful title and content.")
    if any(pattern.search(f"{title}\n{content}") for pattern in SECRET_PATTERNS):
        raise ValueError("Potential credential detected. Remove secrets before saving.")
    recorded_at = datetime.now(timezone.utc).isoformat(timespec="seconds")
    record_id = hashlib.sha256(
        f"{recorded_at}|{title}|{content}".encode("utf-8")
    ).hexdigest()[:16]
    record = {
        "id": record_id,
        "title": title.strip(),
        "category": category,
        "content": content.strip(),
        "status": "verified",
        "source": source.strip(),
        "evidence": evidence.strip(),
        "recorded_at": recorded_at,
    }
    updates = ROOT / "knowledge" / "updates.jsonl"
    updates.parent.mkdir(parents=True, exist_ok=True)
    with updates.open("a", encoding="utf-8") as handle:
        handle.write(json.dumps(record, ensure_ascii=False) + "\n")
    return record_id


def main() -> None:
    parser = argparse.ArgumentParser(description="Append a verified Kartik knowledge update.")
    parser.add_argument("--title", required=True)
    parser.add_argument("--content", required=True)
    parser.add_argument("--category", required=True, choices=sorted(CATEGORIES))
    parser.add_argument("--source", required=True, help="e.g. user-confirmed or public GitHub repository")
    parser.add_argument("--evidence", required=True, help="commit URL, test report, certificate or exact confirmation")
    parser.add_argument("--verified", action="store_true", help="Confirm that this fact has been checked")
    args = parser.parse_args()
    try:
        record_id = add_update(args.title, args.content, args.category, args.source, args.evidence, args.verified)
    except ValueError as exc:
        parser.error(str(exc))
    print(f"Added verified knowledge update: {record_id}")


if __name__ == "__main__":
    main()

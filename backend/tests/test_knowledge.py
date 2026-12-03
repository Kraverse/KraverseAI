from app import knowledge
from app.knowledge import _chunks, retrieve


def test_chunks_preserve_long_paragraph_content():
    text = "word " * 500
    chunks = _chunks(text, size=100)
    assert len(chunks) > 1
    assert "".join(chunks).replace(" ", "") == text.replace(" ", "")


def test_retrieve_reads_markdown_dynamically(tmp_path, monkeypatch):
    (tmp_path / "profile.md").write_text("# Profile\n\nKartik builds Python backend APIs.", encoding="utf-8")
    monkeypatch.setattr(knowledge, "KNOWLEDGE_DIR", tmp_path)
    monkeypatch.setattr(knowledge, "UPDATES_FILE", tmp_path / "updates.jsonl")
    results = retrieve("Kartik Python backend", limit=3)
    assert results
    assert "Python backend APIs" in results[0]["content"]


def test_only_verified_updates_are_retrieved(tmp_path, monkeypatch):
    updates = tmp_path / "updates.jsonl"
    updates.write_text(
        '{"id":"a","title":"Unverified note","category":"skill","content":"Kartik learned Rust programming.","status":"draft","source":"user","evidence":"chat"}\n'
        '{"id":"b","title":"Verified note","category":"skill","content":"Kartik completed Rust programming exercises.","status":"verified","source":"user-confirmed","evidence":"specific user confirmation","recorded_at":"2026-12-03T10:00:00+00:00"}\n',
        encoding="utf-8",
    )
    monkeypatch.setattr(knowledge, "KNOWLEDGE_DIR", tmp_path)
    monkeypatch.setattr(knowledge, "UPDATES_FILE", updates)
    results = retrieve("Rust programming exercises", limit=10)
    assert any("completed Rust programming exercises" in item["content"] for item in results)
    assert all("Unverified note" not in item["content"] for item in results)


def test_status_counts_verified_updates(tmp_path, monkeypatch):
    (tmp_path / "profile.md").write_text("Kartik profile", encoding="utf-8")
    (tmp_path / "updates.jsonl").write_text(
        '{"id":"x","title":"Milestone","content":"Completed milestone evidence.","status":"verified","source":"user","evidence":"confirmation"}\n',
        encoding="utf-8",
    )
    monkeypatch.setattr(knowledge, "KNOWLEDGE_DIR", tmp_path)
    monkeypatch.setattr(knowledge, "UPDATES_FILE", tmp_path / "updates.jsonl")
    status = knowledge.knowledge_status()
    assert status["markdown_documents"] == 1
    assert status["verified_updates"] == 1

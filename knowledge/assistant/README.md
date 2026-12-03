# KraVerse Personal Assistant Knowledge Base

This directory is the curated knowledge layer for Kartik's personal assistant.

## Design principles
- Keep durable facts separate from conversation transcripts.
- Preserve source, timestamp, confidence, and verification status for imported facts.
- Prefer the newest explicit decision when sources conflict; retain older decisions as history where useful.
- Mark ideas, plans, experiments, and completed work distinctly.
- Never infer missing facts or claim a task is complete without evidence.
- Never store API keys, passwords, session cookies, recovery codes, or other credentials.

## Planned structure
- `profile/`: approved biography, education, skills, preferences, goals, and constraints.
- `projects/`: one source file per project, including architecture, status, links, decisions, and known limitations.
- `learning/`: LeetCode/DSA progress, study notes, concepts, and next steps.
- `workflows/`: repeatable workflows and tool preferences across ChatGPT, Claude, Manus, GitHub, and other services.
- `assistant/`: behavior policy, retrieval rules, source precedence, and answer style.
- `imports/`: sanitized source manifests and import audit logs; raw exports should remain outside the public repository unless explicitly approved.

## Source labels
Every imported item should identify its origin (for example, ChatGPT export, GitHub repository, Claude export, Manus task export, or LeetCode submission export) and the date it was captured.

## Privacy
This repository is public. Only publish information intentionally approved for public use. Private transcripts, personal contact details, private repository code, and all credentials must remain out of Git history.

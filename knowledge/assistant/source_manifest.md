# Source collection checklist

| Source | Current access | Needed for a complete import |
|---|---|---|
| ChatGPT | Limited prior-context summaries are available; no complete account export is mounted | ChatGPT data export (conversations JSON/ZIP) |
| GitHub | Connected GitHub access is available | Select repositories and relevant issues/PRs/commits can be indexed |
| Manus | Available connector supports starting research/build tasks, not reading the user's historical workspace/task archive | Export or share links/files for relevant Manus projects and task outputs |
| Claude | No Claude account-history connector is available in this session | Claude conversation export (JSON/ZIP or selected Markdown) |
| LeetCode | No LeetCode account connector is available in this session | Profile URL plus submissions/progress export or selected problem history |
| Other platforms | Not yet identified or connected | Export or share the relevant data; do not send passwords or session cookies |

## Import workflow
1. Receive user-provided exports or links.
2. Parse and normalize into source-attributed facts and project records.
3. Deduplicate repeated facts and retain decision history.
4. Mark each record as verified, user-stated, inferred, planned, or stale.
5. Generate curated Markdown/JSON knowledge files and a manifest.
6. Review privacy and accuracy before committing anything to a public repository.
7. Integrate with retrieval and run question/answer evaluation tests.

## Do not import
- API keys, passwords, access tokens, cookies, recovery codes, or secrets.
- Private messages or third-party personal data unrelated to the assistant's purpose.
- Unverified claims presented as facts.

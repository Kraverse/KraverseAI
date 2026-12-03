# Project Knowledge — Kartik Suresh Katke

This catalogue distinguishes reported implementation from plans. Never convert intended features into completed features.

## DhobiXpert
- Custom domain: https://dhobixpert.com/ ; additional URL: https://dhobyexpert.vercel.app/
- Laundry-service startup/product website; Kartik described being deeply focused for approximately three months during development.
- React/Next.js, APIs and production deployment were discussed; confirm exact personal contributions before detailed claims.
- UI work discussed: visible WhatsApp/Facebook/Instagram/Gmail contacts; fixed one-line announcement ticker with admin-editable message; premium Indian laundry visuals; preserve existing layout, colours and fonts for targeted changes.
- Do not invent title, dates, team size, customers, revenue, scale or business impact.

## HelpDesk AI — earlier Enterprise RAG Assistant
- Repo: https://github.com/Kraverse/HelpDesk-AI-Enterprise-RAG-Assistant
- App: https://kraversehel6desk.streamlit.app/
- Document-grounded support assistant. Reported stack: LangChain, all-MiniLM-L6-v2, FAISS, Hugging Face Qwen/Qwen2.5-7B-Instruct.
- Example knowledge: FAQ, return policy, shipping. Explored NVIDIA/OpenRouter inference and Ask KraVerse. A portfolio online-request failure was observed.
- Keep distinct from the newer HelpDesk AI SaaS.

## HelpDesk AI — newer SaaS
- Repo: https://github.com/Kraverse/HelpDesk-AI
- Goal: enterprise AI customer-support SaaS with tenant isolation, document ingestion, retrieval and support workflows.
- M0 PR #1 reported merged at commit prefix 46fc468d. Reported stack: Next.js App Router 16.4.6, React 19.3.0, TypeScript 5.9.3, Tailwind 4.3.3; FastAPI 0.162.2 / Python 3.12 /health; Docker ports 8000 and 3000.
- At M0 checkpoint, Supabase config, auth, schema, tenant APIs and migrations were not yet implemented beyond placeholder README.
- M1a design: local Supabase CLI; profiles, organizations, organization_members (owner/admin/agent/viewer), audit_logs; PostgreSQL grants/RLS; atomic create_organization RPC; pgTAP isolation tests.
- Owner-approved M1a decision: database-enforced max five organizations per authenticated user.
- M1a excluded support data, Storage, embeddings, RAG, AI providers, hosted Supabase and deployment. M1b blocked pending independent security review and explicit owner authorization.
- Requirements discussed: India phone + Google login; single-OTP forgot-password; PDF/DOCX/TXT/Markdown multi-upload, drag/drop, size limits, duplicate detection, preview/versioning; semantic chunking/cache.
- Workflow: ChatGPT technical lead, Claude reviewer, Manus implementer. Respect explicit milestone approvals.

## MedRAG-X
- App: https://medrag-x.pages.dev ; API hosting reported on Render.
- Medical-information RAG application. Reported stack: Groq openai/gpt-oss-120b, bge-small-en-v1.5 via FastEmbed, FAISS inner-product retrieval.
- Kartik reported 61 tests. Do not imply clinical validation, certification, diagnostic capability or large-scale clinical evaluation.

## ChurnIQ-ML
- Customer churn prediction/classification.
- Reported Logistic Regression CV ROC-AUC ~0.84595; test ROC-AUC ~0.84130.
- Reported Random Forest accuracy ~0.77644.
- Keep model and metric labels attached; accuracy and ROC-AUC are not interchangeable. Dataset/split/features/baseline need confirmation.

## ContextBridge-AI / Context-Sync / Context Transfer
- Browser extension/context-transfer project for moving conversation context between ChatGPT, Claude, Gemini, DeepSeek, Perplexity and Poe.
- Intended to reduce repeated context entry when switching services. JavaScript/browser-extension context.
- Verify exact supported workflows, publication and deployment before calling fully shipped.

## KraVerse AI
- Repo: https://github.com/Kraverse/KraverseAI
- Backend documented: https://kraverse-ai-api.onrender.com
- Personal portfolio/project/interview knowledge assistant.
- Architecture: portfolio chat -> FastAPI -> verified knowledge retrieval -> LLM.
- README documents online Groq API model openai/gpt-oss-120b and local Ollama llama3.2:3b; nomic-embed-text for local embeddings.
- Routes: GET /, /health, /health/ollama, /docs; POST /chat and /chat/online.
- Online route uses keyword retrieval over Markdown files in knowledge/. Local route uses Ollama + SQLite RAG with Groq fallback when configured.
- Keep Groq API key only in backend environment, never frontend or Git.

## RepoDoctor-AI
- Live service reported: https://repodoctor-ai.onrender.com
- Repository-focused AI tool/service. Features, stack, tests and repo URL require confirmation.

## Portfolio
- Live: https://kraverse.github.io/Portfolio/ ; repo: https://github.com/Kraverse/Portfolio
- Built with Freebuff assistance and Manus foundation workflow, as described by Kartik.
- Wants prominent KraVerse AI / Ask KraVerse navigation and detailed project/skills/resume content. Prefer canonical custom domains for projects.

## KraVoice
- Repo included in local index: Kraverse/KraVoice.
- Existing knowledge describes Streamlit audio transcription with downloadable text/subtitle outputs. Stack/status/link require confirmation.

## Other concepts
- Unipolar Desk was an internship-alignment idea, not complete at referenced resume-audit checkpoint.
- n8n AI-agent/email automation is a learning/portfolio goal, not a verified production project.

## Grounding rules
Never conflate similarly named projects. Do not infer implementation from a project title. If feature, metric, date, contribution or deployment status is missing, state that it is unconfirmed.

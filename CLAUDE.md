# CLAUDE.md

This repository is an **LLM Wiki** — a personal second brain maintained by an
LLM agent.

**The operating rules live in [AGENT.md](./AGENT.md). Read it first and follow
it exactly.** It defines the three layers (`raw/`, `wiki/`, schema), page
formats, naming conventions, and the four operations (ingest, query, lint,
maintain-schema).

Key reminders:
- `raw/` is immutable — read sources from it, never edit or delete them.
- You own `wiki/`, `index.md`, and `log.md` — the human never writes wiki pages.
- Keep `index.md` (catalog) and `log.md` (chronological, greppable) current.
- Cross-reference aggressively; flag contradictions; no orphans, no duplicates.

# NK Learning Hub — Agents & MCP (6-Month Upgrade)

> Started: June 14, 2026 · Target: consultant-level depth in AI agents by mid-December 2026
> One place for the whole journey. Learn from the best resources, build on real projects.

This hub consolidates NK's learning into a single 6-month curriculum: **understand agents → master MCP and related protocols → build different types of agents** — all grounded in NK's own projects (`nk-agent`, `bank-analyzer`, `skill45-video`, `nk-website_personal`).

It absorbs the older `claw-learning` (NK//CLAW) roadmap as the advanced build track.

---

## How this works

Every month = one module. Each module has three parts:

1. **`RESOURCES.md`** — the curated, highly-rated things to watch/read/study *first* (official docs, top videos, courses, open-source repos). Quality over quantity.
2. **`NOTES.md`** — your own notes as you learn (write in your words; this is how it sticks).
3. **`lab/`** — the hands-on build on one of your real projects. Learning is proven by building.

**Loop:** read the resources → take notes → do the lab → tick it off in `TRACKER.md`.

---

## Map

| File | What it's for |
|---|---|
| [ROADMAP.md](ROADMAP.md) | The 6-month month-by-month schedule |
| [TRACKER.md](TRACKER.md) | Single source of truth — concept depth, status, weekly log |
| [RESOURCES.md](RESOURCES.md) | Master curated library (all links, deduped) |
| [diagrams/](diagrams/) | Mermaid diagrams (curriculum map, agent loop, MCP, etc.) |
| [modules/](modules/) | One folder per module (m1–m7) |

## Modules

| # | Month | Module | Lab project |
|---|---|---|---|
| M1 | 1 | [What is an agent + tool calling](modules/m1-what-is-an-agent/) | `nk-agent/generator.py` |
| M2 | 2 | MCP deep dive | `nk-agent/mcp/`, `bank-analyzer` |
| M3 | 3 | Agent types & RAG agent | `nk-agent` notes |
| M4 | 4 | Multi-agent orchestration | `skill45-video` |
| M5 | 5 | A2A protocol & gateway | `nk-agent` ↔ skill45 |
| M6+ | 6 | Framework extraction & capstone | NK//CLAW |

---

## Daily reminder

The Learning task that appears each day on my personal NK//OS dashboard is the reminder — generated from the next item in [TRACKER.md](TRACKER.md).

## Sync to a dashboard (optional)

`sync_curriculum.py` can push this curriculum + progress to your own Supabase (read by a dashboard — see [DASHBOARD-SYNC.md](DASHBOARD-SYNC.md)). It **never hardcodes credentials**: copy [`.env.example`](.env.example) to `.env` (git-ignored) and set `SUPABASE_URL` + `SUPABASE_ANON_KEY`, or set them as env vars, or point `SUPABASE_ENV_FILE` at an existing `.env`. Then:

```bash
python sync_curriculum.py
```

## Commands (via the `claw-learning` skill)

- `continue learning` → current module + next step
- `learning status` → concept master list with depth
- `explain [concept]` → deep explanation of a concept

---

## Principles

- **Local-first & free:** Ollama / llama.cpp + Claude Desktop (subscription) as MCP host. No API keys, no cloud bill.
- **Build on real projects:** every lab improves something you actually use.
- **Best sources only:** official docs and high-reputation creators, not random tutorials.

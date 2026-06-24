# Dashboard sync — how the curriculum reaches NK//OS

**Markdown is the single source of truth.** You maintain everything in the
`learning/` markdown files; the NK//OS website is a **read-only mirror**. No more
ticking in two places.

```mermaid
flowchart LR
    CL["modules/&lt;slug&gt;-*/CHECKLIST.md<br/><i>(items + your ticks — edit weekly)</i>"]
    META["curriculum.json<br/><i>(module metadata — edit rarely)</i>"]
    SYNC["sync_curriculum.py"]
    CUR[("Supabase<br/>learning_curriculum<br/><i>items (definition)</i>")]
    PROG[("Supabase<br/>learning_modules<br/><i>status / % / ticks</i>")]
    WEB["NK//OS Learning page<br/><i>(read-only)</i>"]
    CL --> SYNC
    META --> SYNC
    SYNC -->|items| CUR
    SYNC -->|status, progress, checklist| PROG
    CUR --> WEB
    PROG --> WEB
```

## Who owns what
- **`modules/<slug>-*/CHECKLIST.md`** — the checklist items AND your ticks
  (`- [ ]` / `- [x]`). This is where you work. Section headers (`## Week 2 …`,
  `### Session 1 …`) become group labels on the dashboard.
- **`curriculum.json`** — module **metadata only** (title, track, month, summary,
  lab). Edit it only when adding/renaming a module. No checklist items live here
  anymore — they're parsed from the CHECKLIST.md files.
- **`learning_curriculum`** / **`learning_modules`** tables — serving copies,
  overwritten by the sync. Don't edit by hand.
- The website **reads** both and renders. It no longer writes anything.

## The one command
```bash
cd Projects/learning
python sync_curriculum.py        # parses CHECKLIST.md + curriculum.json → Supabase
```
Then refresh the NK//OS Learning page. Status/%/ticks are derived from the
checkboxes: all ticked → **done**, some → **active**, the next module up → **active**.

> A module with no CHECKLIST.md yet (m2–m6) syncs its metadata only and shows
> "no checklist yet" — its progress row is left untouched until you author one.

## One-time setup (run once in your Supabase SQL editor)
1. [`supabase/learning_curriculum.sql`](supabase/learning_curriculum.sql)  — definition table
2. [`supabase/learning_modules.sql`](supabase/learning_modules.sql)     — progress table

## Credentials
`sync_curriculum.py` **never hardcodes creds**. It reads `SUPABASE_URL` /
`SUPABASE_ANON_KEY` (or `NEXT_PUBLIC_*`) from: env vars → a file in
`SUPABASE_ENV_FILE` → a local `./.env` (git-ignored). See [`.env.example`](.env.example).

> **Trade-off (by design):** because markdown is the source, any dashboard that
> reads these tables is read-only — you edit markdown + sync, not the web. Upside:
> no drift, no double-entry, notes/labs live next to the checklist. Module metadata
> still sits in `curriculum.json` (stable, rarely touched) as the "module catalog."

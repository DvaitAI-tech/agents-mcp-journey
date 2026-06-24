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

## One-time setup (run once in Supabase SQL editor)
1. `nk-website_personal/supabase/learning_curriculum.sql`  — definition table
2. `nk-website_personal/supabase/learning_modules.sql`     — progress table

## Run the dashboard locally
```bash
cd Projects/nk-website_personal
npm run dev                      # http://localhost:3000 → Learning tab
```

> **Trade-off (by design):** because markdown is the source, the dashboard is
> read-only — you can't tick on the web anymore; you edit markdown + sync. That's
> the cost of "one place." Upside: no drift, no double-entry, and your notes/labs
> live next to the checklist. Module metadata still sits in `curriculum.json`
> (not markdown) because it's stable and rarely touched — accept that one small
> JSON file as the "module catalog."
>
> Creds: `sync_curriculum.py` auto-finds `SUPABASE_URL`/`ANON_KEY` (or the
> `NEXT_PUBLIC_*` names) from env vars or `nk-website_personal/.env.local`.

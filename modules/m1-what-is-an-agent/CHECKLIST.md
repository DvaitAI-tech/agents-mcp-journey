# M1 Checklist — tick as you go

> This file is YOURS to edit. Change `- [ ]` to `- [x]` when done (or just write "done 06-16" next to it).
> Module 1 runs over ~4 weeks. Week starts **Monday**. Don't rush — depth > speed.
> Today reference: started Tue 2026-06-16 (Week 1).

## Week 1 (Mon 2026-06-15 → Sun 2026-06-21) — What is an agent + the loop
- [x] Ran `tool_loop.py` — saw a tool get called  *(done together 06-16)*
- [x] Ran `news_agent.py` — saw the model choose to search (or not)  *(done together 06-16)*
- [x] Walked the `generator.py` dissection (workflow vs agent)  *(done together 06-16)*
- [x] Read **ARCHITECTURE.md** and the 4-part model
- [x] Did **exercise-architecture.md** Part 1 (label the 8 sections) — checked against answer key
- [x] Did **exercise-architecture.md** Part 2 (added a `current_time` tool, saw it fire)
- [x] Wrote my own answers in **NOTES.md** (verdict table + control-inversion in one sentence)

## Week 2 (Mon 2026-06-22 → Sun 2026-06-28) — Tool / function calling, deeper
> Goal: define a tool, watch the model *choose* it, watch it *recover* when the tool fails.
> 3 short sessions (~45 min each), spread across the week. Sunday = buffer.

### Session 1 — Read (Mon/Tue)
- [x] 📄 **Tool use with Claude** (Anthropic) — the 4-step shape: define JSON-schema tool → model emits `tool_use` → you run it → feed back `tool_result`
   https://docs.claude.com/en/docs/agents-and-tools/tool-use/overview
- [x] 📝 **Function Calling** (Prompt Engineering Guide) — why the tool *description* is prompt engineering
   https://www.promptingguide.ai/applications/function_calling
- [x] 📄 **Ollama tool support** — how local models (Llama 3.1+) expose tools; the format `tool_loop.py` uses
   https://ollama.com/blog/tool-support
- [x] Wrote 3 bullets of notes per resource

### Session 2 — Build (Wed/Thu)
- [x] Added a **3rd** tool of my own to `tool_loop.py` (e.g. `word_count`)
- [x] Added a **4th** tool (e.g. `random_pick`)
- [x] Ran it and confirmed the model calls *my* new tool (not just the built-ins)

### Session 3 — Break (Fri/Sat)
- [x] Made one tool **throw an error on purpose** (raise / return junk)
- [x] Watched the model **observe the error and recover** — the core lesson of the loop
- [x] Wrote 4 bullets in NOTES.md §2 (tool calling: model emits intent, my code is the runtime + error handler)

## Week 3 (Mon 2026-06-29 → Sun 2026-07-05) — ReAct pattern
- [ ] Read **ReAct Prompting** (Prompt Engineering Guide)
- [ ] Started **Hugging Face AI Agents Course — Unit 1**
- [ ] Notes written

## Week 4 (Mon 2026-07-06 → Sun 2026-07-12) — Consolidate + finish M1
- [ ] Can name the 4 parts from memory and point to each in code
- [ ] Stretch: wrapped nk-agent's real Tavily `search_news` as a tool (Q5 made fully real)
- [ ] Finished Lilian Weng + "Building effective agents"
- [ ] Updated TRACKER.md → mark M1 done, ready for M2

---

**Rule we agreed:** if a week's boxes aren't ticked, we don't jump ahead — we finish first.

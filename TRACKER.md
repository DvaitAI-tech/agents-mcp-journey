# Learning Tracker — single source of truth

> Update this as you go. The daily NK//OS Learning task is generated from the next unchecked item here.
> Depth key: ⬜ not started · 🟡 learning / in progress · 🟢 production (built & understood)

## Current position

- **Module:** M1 — What is an agent & tool calling (Weeks 1–2 DONE ✅ — agent loop + tool/function calling built, broken, and understood)
- **Week:** 3 (of 26) — Mon 2026-06-29 → Sun 07-05 (NOT STARTED — Week 2 finished ahead of pace; NK on other projects until then)
- **Next step:** M1 Week 3 — *ReAct pattern*. Read **ReAct Prompting** (Prompt Engineering Guide) + start **Hugging Face AI Agents Course — Unit 1**, then notes. See [m1 CHECKLIST](modules/m1-what-is-an-agent/CHECKLIST.md). Lilian Weng + "Building effective agents" parked for Week 4.

---

## Module progress

| # | Module | Resources read | Notes written | Lab done | Status |
|---|---|---|---|---|---|
| M1 | What is an agent & tool calling | 🟡 (core read; deep reads in Wk4) | ✅ (synthesis + Wk2 notes) | ✅ (built+broke tools) | 🟡 Wk3 (ReAct next) |
| M2 | MCP deep dive | ⬜ | ⬜ | ⬜ | ⬜ |
| M3 | Agent types & RAG agent | ⬜ | ⬜ | ⬜ | ⬜ |
| M4 | Multi-agent orchestration | ⬜ | ⬜ | ⬜ | ⬜ |
| M5 | A2A protocol & gateway | ⬜ | ⬜ | ⬜ | ⬜ |
| M6 | Framework extraction & capstone | ⬜ | ⬜ | ⬜ | ⬜ |

---

## Concept master list

Merged from the older NK//CLAW roadmap and extended with the new foundations/protocol concepts.

### Already at production depth (built in nk-agent)
| Concept | Category | Depth |
|---|---|---|
| Ollama + local LLMs | LLM | 🟢 |
| LangChain basics | Agent | 🟢 |
| Custom MCP server (basic) | Protocol | 🟡 |
| Flask / REST APIs | Backend | 🟢 |
| Supabase / Postgres | DB | 🟢 |

### Foundations (M1–M2)
| Concept | Category | Depth | Module |
|---|---|---|---|
| What an agent is (vs an LLM) | Agent | 🟢 | M1 |
| The agent loop (perceive→decide→act) | Agent | 🟢 | M1 |
| Function / tool calling spec | Agent | 🟢 | M1 |
| Tool-calling loop on local models | Agent | 🟢 | M1 |
| ReAct pattern | Agent | 🟡 | M1 |
| MCP architecture (host/client/server) | Protocol | ⬜ | M2 |
| MCP primitives (tools/resources/prompts) | Protocol | ⬜ | M2 |
| MCP transports (stdio, HTTP/SSE) | Protocol | ⬜ | M2 |
| FastMCP server build | Protocol | ⬜ | M2 |
| Connecting MCP to Claude Desktop | Protocol | ⬜ | M2 |
| MCP security boundaries | Security | ⬜ | M2 |

### Building agents (M3–M4)
| Concept | Category | Depth | Module |
|---|---|---|---|
| Agent types taxonomy | Agent | ⬜ | M3 |
| Embeddings | RAG | ⬜ | M3 |
| Chunking strategies | RAG | ⬜ | M3 |
| ChromaDB | RAG | ⬜ | M3 |
| Retrieval (top-k, cosine, hybrid/BM25) | RAG | ⬜ | M3 |
| RAG pipeline (ingest→embed→store→retrieve) | RAG | ⬜ | M3 |
| LangGraph (nodes/edges/state) | Agent | ⬜ | M4 |
| Self-evaluation loops | Agent | ⬜ | M4 |
| Supervisor/worker vs handoff patterns | Agent | ⬜ | M4 |

### Protocols & framework (M5–M6)
| Concept | Category | Depth | Module |
|---|---|---|---|
| A2A protocol (agent cards, discovery) | Protocol | ⬜ | M5 |
| Task delegation between agents | Protocol | ⬜ | M5 |
| Telegram / Discord gateway | Gateway | ⬜ | M5 |
| asyncio (Python) | Backend | ⬜ | M5 |
| Multi-model routing | Models | ⬜ | M5 |
| VRAM math + quantization | Models | ⬜ | M5 |
| Framework design | Architecture | ⬜ | M6 |
| Prompt-injection security | Security | ⬜ | M6 |
| Agent observability | Infra | ⬜ | M6 |
| Evals / testing agents | QA | ⬜ | M6 |

---

## Weekly log

| Week | Dates | What I learned / built |
|---|---|---|
| 1 | 2026-06-14 → | Hub created. Mermaid installed. NK//OS Learning dashboard + daily-reminder pipeline built. Starting M1: agent fundamentals + generator.py dissection. |
| 2 | 2026-06-16 | M1 deepened: ran tool_loop.py + news_agent.py (saw tools fire / not fire), learned hallucination≠search and small-model tool unreliability. Lesson 2 — agent architecture (4 parts + control inversion + MCP bridge). |
| 1 | 2026-06-16 | M1 hands-on COMPLETE: did the architecture exercise (6/8, Tools-vs-Memory clarified), added a working `current_time` tool, can explain the loop + control inversion. Curriculum→Supabase sync built (single source of truth). Remaining: NOTES synthesis + 2 core readings, then M2. |
| 1 | 2026-06-20 | M1 Week 1 CLOSED ✅ — NOTES.md synthesis written (verdict table + control-inversion). All 7 Week-1 boxes ticked. Planned Week 2 (tool/function calling deeper) as 3 sessions in the CHECKLIST. |
| 2 | 2026-06-22 → 06-24 | M1 Week 2 COMPLETE ✅ (ahead of pace) — read tool-calling docs; built `word_count` + `random_pick`; saw multi-tool chaining (random_pick → calculator). Broke `word_count` (returned -5000) and watched the model loop on junk then **hallucinate** a confident wrong answer. Key lessons: schema must be registered + param names must align; junk output is more dangerous than a clear error; know a tool's limitations before trusting it. |

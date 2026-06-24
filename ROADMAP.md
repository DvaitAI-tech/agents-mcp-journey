# 6-Month Roadmap — Agents & MCP

> June 14, 2026 → mid-December 2026 · ~1 module/month · weekly readings + one lab each

Pace: read the module's curated resources across the month, take notes, and complete the lab. Tick concepts in [TRACKER.md](TRACKER.md). It's fine to go faster — the months are a floor, not a ceiling.

```mermaid
gantt
    title NK 6-Month Agents & MCP Roadmap
    dateFormat YYYY-MM-DD
    axisFormat %b
    section Foundations
    M1 Agents & tool calling      :m1, 2026-06-14, 30d
    M2 MCP deep dive              :m2, after m1, 30d
    section Building agents
    M3 Agent types & RAG          :m3, after m2, 30d
    M4 Multi-agent orchestration  :m4, after m3, 30d
    section Protocols & framework
    M5 A2A protocol & gateway     :m5, after m4, 30d
    M6 Framework & capstone       :m6, after m5, 40d
```

---

## Month 1 — Agent foundations & tool calling  (Weeks 1–4)
**Goal:** Know what an agent actually is, and the tool/function-calling loop it runs on.
- **Concepts:** LLM vs agent; the perceive→decide→act loop; planning / memory / tool-use; function-calling spec (JSON-schema tools); the ReAct pattern.
- **Resources:** Lilian Weng "LLM Powered Autonomous Agents"; HF AI Agents Course (Unit 1); Anthropic Tool Use docs; Prompt Engineering Guide (function calling + ReAct).
- **Lab:** Dissect `nk-agent/agent/generator.py` — is it a real agent loop? (No — it's a hardcoded pipeline.) Then build a tool-calling loop on Ollama with a calculator + file-reader tool, and a minimal ReAct agent.
- **Module:** [modules/m1-what-is-an-agent/](modules/m1-what-is-an-agent/)

## Month 2 — MCP deep dive  (Weeks 5–8)  ← priority protocol
**Goal:** Understand and build Model Context Protocol servers; connect them to Claude Desktop.
- **Concepts:** host / client / server; primitives (tools, resources, prompts); transports (stdio, HTTP/SSE); security boundaries.
- **Resources:** modelcontextprotocol.io spec; Anthropic MCP announcement; MCP Python SDK / FastMCP; HF MCP Course; Composio "The Guide to MCP I Never Had"; official servers repo + registries.
- **Lab:** Annotate `nk-agent/mcp/server.py`; build a FastMCP server wrapping `bank-analyzer`; connect it to Claude Desktop and call its tools.

## Month 3 — Agent types & RAG agent  (Weeks 9–12)  *(absorbs NK//CLAW Phase 3)*
**Goal:** Build the major agent archetypes; give nk-agent real semantic memory.
- **Concepts:** reflex / ReAct / RAG / planning agents; embeddings; chunking; ChromaDB; retrieval (top-k, cosine, hybrid/BM25).
- **Resources:** HF Agents Course (RAG units); smolagents; ChromaDB docs; Agentic RAG surveys.
- **Lab:** RAG agent over NK's notes using ChromaDB + `nomic-embed-text` (via Ollama) — replaces nk-agent's flat file_reader.

## Month 4 — Multi-agent orchestration  (Weeks 13–16)  *(absorbs NK//CLAW Phase 4)*
**Goal:** Coordinate multiple agents; understand orchestration patterns.
- **Concepts:** LangGraph (nodes/edges/state, conditional routing); ReAct + self-evaluation; supervisor/worker vs handoff patterns.
- **Resources:** LangGraph docs; LangChain "Choosing the Right Multi-Agent Architecture"; CrewAI; AG2/AutoGen.
- **Lab:** Orchestrate `skill45-video` as a crew: research → script → render.

## Month 5 — A2A protocol & gateway  (Weeks 17–20)  *(absorbs NK//CLAW Phases 1–2, 5)*
**Goal:** Agent-to-agent interoperability + a mobile gateway.
- **Concepts:** A2A (agent cards, discovery, task delegation); Telegram/Discord gateway; intro to multi-model routing (VRAM math, quantization).
- **Resources:** a2a-protocol.org spec; a2aproject/A2A repo; Google "Announcing A2A"; python-telegram-bot docs.
- **Lab:** Make two agents talk via A2A (nk-agent ↔ a skill45 content agent); Telegram gateway to approve/query from phone (feeds NK//OS reminders).

## Month 6 — Framework extraction & capstone  (Weeks 21–26)  *(absorbs NK//CLAW Phase 6)*
**Goal:** Generalize everything into the reusable NK//CLAW framework — the consultant deliverable.
- **Concepts:** framework design; prompt-injection security; agent observability; evals/testing agents.
- **Resources:** Anthropic "Building effective agents"; agent eval guides; awesome-agent-orchestrators.
- **Lab:** Extract generic gateway/agent/mcp/rag into `nk-claw/`; capstone = a polished multi-agent system + the completed NK//OS Learning dashboard.

---

## NK//OS integration (runs in parallel from end of Month 1)
A `learning_modules` table + a `Learning.tsx` dashboard section visualize progress; `nk-agent/agent/learning_task.py` pushes the next step as a daily Learning task = the reminder. See [TRACKER.md](TRACKER.md) and the plan file.

# M1 · Lesson 2 — Agent architecture, made clear

> You've run the loop. Now let's name the parts so the *architecture* is obvious.
> Diagram: [../../diagrams/agent-architecture.svg](../../diagrams/agent-architecture.svg)
> (or read the inline version below — renders in VSCode markdown preview)

---

## Every agent is just 4 parts

Forget frameworks for a second. **Any** agent — yours, LangChain's, OpenAI's — is these four things:

| Part | What it is | In your code |
|---|---|---|
| 🧠 **Brain** | The LLM. Reasons and *decides the next action*. It only outputs text/JSON — it never does anything itself. | the `chat()` / `_ollama_generate()` call to Ollama |
| 🛠️ **Tools** | Functions that touch the real world (math, web, files, DB). | `calculator`, `read_file`, `search_news` |
| 📝 **Memory** | What the agent remembers. At minimum: the running `messages` list. | the `messages` array you append to |
| 🔁 **Orchestrator (the loop)** | *Your* code. Sends context to the brain, runs the tool the brain asks for, feeds the result back, repeats. | the `for step in range(...)` loop |

The Brain is smart but trapped — no internet, no clock, no file access (that's why `generator.py` *hallucinated* news). **Tools** are its hands. **Memory** is its notepad. **The Orchestrator** is the nervous system wiring them together. That's the whole architecture.

```mermaid
flowchart TB
    GOAL([User goal]) --> ORCH
    subgraph AGENT [The Agent]
        ORCH["Orchestrator / Loop<br/>(your Python)"]
        BRAIN["Brain (LLM)<br/>decides next action"]
        MEM["Memory<br/>messages so far"]
        TOOLS["Tools<br/>calculator, search_news, read_file"]
        ORCH -->|"1 goal + history + tools"| BRAIN
        BRAIN -->|"2 call search_news(topic)"| ORCH
        ORCH -->|"3 run it"| TOOLS
        TOOLS -->|"4 observation"| ORCH
        ORCH -->|"5 append"| MEM
        MEM -.->|included each turn| ORCH
        BRAIN -->|"2b no tool: done"| DONE([Final answer])
    end
    TOOLS -->|reach outside| WORLD[("Web · files · APIs")]
```

---

## The one idea that makes it "an agent": control inversion

In a normal program **you** write the steps. In an agent, you hand the **Brain** a list of tools and let *it* choose the steps. You only run what it asks for.

- **Workflow** (`generator.py`): *you* decide — fetch news → read notes → call LLM once. Fixed.
- **Agent** (`news_agent.py`): the *Brain* decides — "do I need news? then call `search_news`." Dynamic.

Same four parts could exist in both; what changes is **who's driving the loop.**

---

## Map your three scripts onto the architecture

This is the exercise — see the same skeleton in each:

| | Brain | Tools | Memory | Loop | Verdict |
|---|---|---|---|---|---|
| `generator.py` | Ollama (1 call) | ❌ none | Supabase buckets (read once) | ❌ no loop | **Workflow** |
| `tool_loop.py` | Ollama | calculator, read_file | `messages` list | ✅ yes | **Agent** |
| `news_agent.py` | Ollama | search_news | `messages` list | ✅ yes | **Agent** (decides) |

> Notice: going from `generator.py` to `news_agent.py`, you didn't add "AI magic." You added a **tool** and a **loop**, and moved the *decision* into the Brain. That's it. That's the architecture.

---

## Where MCP fits (your bridge to M2)

Right now your **Tools** are Python functions hard-wired into one script. The obvious next question: *what if you want the same tool usable by many agents — or by Claude Desktop?*

That's **exactly** what MCP (Module 2) standardizes. MCP is a **universal plug for the Tools box**: instead of redefining `search_news` in every script, you run it once as an MCP *server*, and any MCP *host* (Claude Desktop, your agent, someone else's agent) can discover and call it.

```mermaid
flowchart LR
    subgraph TODAY [M1 — today]
      A1[your agent] --> T1[tools hard-coded inside it]
    end
    subgraph NEXT [M2 — MCP]
      H1[Claude Desktop] --> S[(MCP server:<br/>search, files, DB)]
      H2[your agent] --> S
      H3[other agents] --> S
    end
```

So M2 isn't a new topic — it's **the same Tools box, made shareable.** That's why we did this lesson first.

---

## Done when
- You can name the 4 parts from memory and point to each in `tool_loop.py`.
- You can explain "control inversion" in one sentence.
- You've filled the verdict table yourself in [NOTES.md](NOTES.md).

Then tick **M1 concepts** in [TRACKER.md](../../TRACKER.md) and you're ready for M2.

# M1 Notes — What is an agent + tool calling

> A primer to get you started, then **write your own notes underneath each section** as you go
> through the resources. Explaining it in your own words is what makes it stick.

---

## 1. LLM vs Agent (the core distinction)

A plain **LLM call** is one-shot: text in → text out. It can't *do* anything in the world.

An **agent** wraps an LLM in a loop where the model can:
- **decide** what to do next (reason / plan),
- **act** by calling a **tool** (search, read a file, run code, hit an API),
- **observe** the tool's result,
- and repeat until the task is done.

> Mental model (Lilian Weng): **Agent = LLM + Planning + Memory + Tool use.**

The key shift: in an agent, *the model controls the flow*. In a fixed pipeline, *you* control the flow and the LLM is just one step. Anthropic's "Building effective agents" calls these **agents** vs **workflows** — and the honest advice is: use the simplest thing that works. Most "agents" should be workflows.

**The agent loop:**

```mermaid
flowchart LR
    U[User goal] --> M{LLM reasons:<br/>need a tool?}
    M -- yes --> T[Call tool]
    T --> O[Observe result]
    O --> M
    M -- no --> A[Final answer]
```

_Your notes:_

---

## 2. Function / tool calling — the engine

This is the mechanism that lets the model "act". The flow:

1. **You define tools** as JSON schemas: a name, a description, and typed parameters.
   {"name": "calculator", "description": "Evaluate a math expression",
    "parameters": {"type": "object", "properties": {"expr": {"type": "string"}}, "required": ["expr"]}}
2.**You send** the user message + the tool list to the model.
3. **The model replies** either with a normal answer, OR with a *tool call*: "call `calculator` with `{expr: "12*7"}`".
4. **Your code runs** the actual function (the model never runs it — it just asks).
5. **You append** the result as a `tool` message and call the model again.
6. The model uses the result to answer (or calls another tool).

Important truths:
- The model **does not execute** anything. It only emits structured intent. *You* are the runtime.
- Tool **descriptions are prompt engineering** — vague descriptions = wrong tool calls.
- This same shape underlies MCP (M2): MCP is a *standard way to expose tools* to any model/host.

_Your notes:_

---

## 3. ReAct (Reason + Act)

ReAct = interleave **Thought → Action → Observation** in the loop, so the model reasons out loud before each action and adjusts based on what it observes. It's the most common pattern behind "thinking" tool-using agents. Modern tool-calling APIs bake in a lot of this, but understanding the raw pattern explains *why* agents behave the way they do.

_Your notes:_

---

## 4. Agent types (preview — full treatment in M3)

- **Reflex / simple** — fixed rule or single LLM call, no loop.
- **Tool-using / ReAct** — the loop above.
- **RAG agent** — retrieves relevant context before answering (M3).
- **Planning agent** — makes a multi-step plan, then executes (sometimes re-plans).
- **Multi-agent** — several agents with roles coordinate (M4).

_Your notes:_

---

## 5. So… is `nk-agent` an agent?

Do the [lab](lab/) to answer this concretely. Short version: `generator.py` is a **fixed pipeline / workflow**, not an agent loop — it always runs the same steps in the same order and the LLM never decides to call a tool. That's a perfectly good design for its job, but naming it precisely is the lesson.

_Your conclusion after the lab:_

## 24/06/2026 Note
what i am thinking it as per the model which have the capability to use the toole is being trained on spcific condition. Then that model get capability of function calling. every even chatgpt and olama and the claude ai has function calling functionality.
## 24/06/2026 Note Eveining
* during the expriment what i observer if we don't configure the function correctly model will give the some different ans
* if some anexpend ans come it detect the erro or it random but we can trust 
* promts also metter al lot if you give some thing unambiguse it will not work correctly
* besicly we need to know the limitation of anything if we do it 

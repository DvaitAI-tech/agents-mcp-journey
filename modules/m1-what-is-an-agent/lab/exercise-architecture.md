# M1 Exercise — Label the 4 parts in `tool_loop.py`

Goal: cement the architecture by finding each of the 4 parts **in real code you ran**.
Open [tool_loop.py](tool_loop.py) side-by-side. For each section below, write which
part it is — 🧠 Brain · 🛠️ Tools · 📝 Memory · 🔁 Orchestrator (loop) — and one line on *why*.

Don't peek at the answer key until you've filled all 8.

---

## Fill this in (in NOTES.md or right here)

| # | Code section in `tool_loop.py` | Which part? | Why? |
|---|---|---|---|
| 1 | The `TOOLS = [...]` list (the JSON schemas) | Memory |it storing the data related to tools |
| 2 | The `tool_calculator()` / `tool_read_file()` functions | tools |performing the tasks |
| 3 | The `DISPATCH = {...}` dict | tools | selecting execution the function |
| 4 | The `chat()` function (the `urllib` call to Ollama) | brain | we are sending the message to it|
| 5 | `messages = [ {system...}, {user...} ]` at the top of `run()` | brain | the data what we send |
| 6 | The `for step in range(1, max_steps + 1):` line | loop | reading the response then it process other |
| 7 | `msg = chat(messages)` inside the loop | Orchestarator | respone of the brain |
| 8 | `messages.append({"role": "tool", ...})` | Orchestarator | preparing the dat for next loop |

**Bonus question:** In which numbered section does *control inversion* actually happen —
i.e. where does the **model's choice** decide what your Python does next? (Hint: look at
what `run()` does with `msg.get("tool_calls")`.)

---

## Then a tiny code change (proves you get it)

Add a **third tool** that exposes something the Brain otherwise can't know. Easiest:
`current_time` (the model has no clock — remember the hallucinated `2023-10-15` date).

1. Add its schema to `TOOLS`.
2. Implement it: `import datetime` → return `datetime.datetime.now().isoformat()`.
3. Add it to `DISPATCH`.
4. Run: `python tool_loop.py "What's the exact time right now?"`

If you see `[step 1] model -> call current_time(...)` and a real timestamp in the answer,
you've just proven you understand all 4 parts — you added a **Tool**, the **Brain** chose
it, the **Loop** ran it, and the result went into **Memory**.

---

<details>
<summary>📋 Answer key (open after you've tried)</summary>

| # | Part | Why |
|---|---|---|
| 1 | 🛠️ **Tools** (definitions) | The *menu* the Brain sees — names + schemas it can request. |
| 2 | 🛠️ **Tools** (implementations) | The actual code that touches the world. The Brain never runs these. |
| 3 | 🛠️ **Tools** (wiring) | Maps the name the Brain emits → your real function. Part of the tools layer. |
| 4 | 🧠 **Brain** | The single point where the LLM reasons and decides. Everything else is plumbing. |
| 5 | 📝 **Memory** | The conversation state. Re-sent every turn so the Brain has context. |
| 6 | 🔁 **Orchestrator** | The loop itself — the cycle that makes it an agent, not a one-shot call. |
| 7 | 🔁→🧠 **Orchestrator invoking the Brain** | Loop hands current Memory to the Brain and gets its decision back. |
| 8 | 📝 **Memory** | Appending the observation so the Brain can use it next turn. |

**Bonus:** Control inversion happens at **#7 → the `if not tool_calls:` branch**. The
Brain's reply *decides* whether your Python runs a tool (#3/#2) or stops with a final
answer. Your code obeys the model's choice — that's the inversion.

</details>

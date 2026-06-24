# M1 Lab — Dissect a pipeline, then build a real agent loop

Two parts. Part A is reading + analysis (no code). Part B is hands-on against your local Ollama.

---

## Part A — Is `nk-agent` a real agent? (analysis)

Open [`nk-agent/agent/generator.py`](../../../../nk-agent/agent/generator.py) and answer in `NOTES.md`. Tick each as you answer it:

- [ ] **Q1 Trace the flow.** List the steps `generate_tasks()` runs, in order. (Hint: read buckets → news → notes → build prompt → call Ollama → parse.)
- [ ] **Q2 Who decides the order?** Does the LLM ever choose *which* step happens next, or is the sequence hardcoded in Python?
- [ ] **Q3 Does the model call any tools?** Look at `_ollama_generate()` — is there a `tools` parameter? What does `"format": "json"` do?
- [ ] **Q4 Verdict:** Is this an *agent* or a *workflow* (per Anthropic's definition)? Why?
- [ ] **Q5 What would make it an agent?** Name the smallest change that would let the LLM decide to (e.g.) search the web *only when needed*.

> Expected conclusion: it's a **workflow** — a fixed pipeline. The model fills in content but never controls flow or calls tools. That's fine for its job; the point is to name it precisely. You'll turn this into a real loop in Part B.

---

## Part B — Build a tool-calling loop on Ollama

Goal: experience the loop `prompt → model asks for a tool → you run it → feed result back → model answers`.

### Prereqs
- Ollama running with a **tool-capable** model. You already have `qwen2.5:7b` and `qwen2.5:14b`
  (both support tool calling) — the script defaults to `qwen2.5:7b`. To use another:
  ```bash
  ollama serve                      # usually already running on http://localhost:11434
  # optional: OLLAMA_MODEL=qwen2.5:14b python tool_loop.py "..."
  ```
  Note: `deepseek-r1:8b` is a *thinking* model without tool support — don't use it here.

### Run the reference implementation
A complete, commented, zero-dependency implementation is in [`tool_loop.py`](tool_loop.py):

```bash
python tool_loop.py "What is 1394 * 27, and then add the number of lines in this file?"
```

It exposes two tools to the model — `calculator` and `read_file` — and prints every step of the loop (the model's tool call, your execution, the result fed back, the final answer). Read the code top-to-bottom; the comments explain each part of the function-calling protocol.

### Your tasks (this is where the learning happens) — tick as you go
- [ ] **Run it** and watch the loop. Confirm you see a tool call, a tool result, then a final answer.
- [ ] **Add a third tool** — e.g. `current_time` (returns the real time) or `word_count`. Define its JSON schema, add it to `TOOLS`, implement the Python function, add it to `DISPATCH`. Ask a question that forces the model to use it. *(This is also exercise-architecture.md Part 2.)*
- [ ] **Break it on purpose:** make the calculator return an error for invalid input and watch how the model recovers when you feed the error back as the observation.
- [ ] **Connect to nk-agent (stretch):** wrap nk-agent's `web_search.search_ai_news()` as a tool so the model can decide *when* to fetch news — the exact change from Part A, Q5.

### Done when
- [ ] The reference loop runs and returns a correct answer using at least one tool.
- [ ] You've added and successfully triggered your own third tool.
- [ ] You can explain, in `NOTES.md`, the difference between what `generator.py` does and what `tool_loop.py` does.

Then tick **M1 · Lab done** in both [CHECKLIST.md](../CHECKLIST.md) and [TRACKER.md](../../../TRACKER.md).

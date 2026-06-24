# M1 Resources — What is an agent + tool calling

> Watch/read these (roughly in order) before and during the lab. Don't try to do all at once —
> spread across the 4 weeks. Tick `- [ ]` → `- [x]` as you finish each.
> Legend: 📄 docs · 📝 article · 🎥 video/course · 💻 repo

## Week 1 — what an agent actually is
- [ ] 📝 **LLM Powered Autonomous Agents** — Lilian Weng. *The* foundational read: agent = LLM + planning + memory + tools. Read sections on Planning and Tool Use closely.
   https://lilianweng.github.io/posts/2023-06-23-agent/
- [ ] 📝 **Building effective agents** — Anthropic. Crucial distinction: *workflows* (fixed paths) vs *agents* (the model controls the flow). Explains when you actually need an agent.
   https://www.anthropic.com/research/building-effective-agents

## Week 2 — function / tool calling (the engine under agents)
- [ ] 📄 **Tool use with Claude** — Anthropic docs. The clearest spec of how tool/function calling works: you define tools as JSON schemas, the model emits a tool call, you run it, you feed the result back.
   https://docs.claude.com/en/docs/agents-and-tools/tool-use/overview
- [ ] 📝 **Function Calling** — Prompt Engineering Guide. Short, concrete.
   https://www.promptingguide.ai/applications/function_calling
- [ ] 📄 **Ollama tool support** — how local models (Llama 3.1+) expose tools. You'll use this in the lab.
   https://ollama.com/blog/tool-support

## Week 3 — the ReAct pattern
- [ ] 📝 **ReAct Prompting** — Prompt Engineering Guide. Thought → Action → Observation → repeat.
   https://www.promptingguide.ai/techniques/react

## Week 3–4 — structured course + hands-on
- [ ] 🎥 **Hugging Face AI Agents Course — Unit 1** (free, certified). Best structured intro; works great with local models.
   https://huggingface.co/learn/agents-course
- [ ] 💻 **smolagents** — Hugging Face. ~1k lines, code-first, runs on local Ollama models. Skim the source to see a real (tiny) agent loop.
   https://github.com/huggingface/smolagents

## Optional deeper
- [ ] 🎥 **Agentic AI** — Andrew Ng / DeepLearning.AI. https://www.deeplearning.ai/courses/agentic-ai/

---

**The one-sentence goal of M1:** be able to explain — and *show in code* — the loop
`prompt → model decides to call a tool → run tool → feed result back → model answers`,
and to point at exactly where `nk-agent` does and doesn't do this.

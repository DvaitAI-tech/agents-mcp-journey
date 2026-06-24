# Master Resource Library

> Curated via web research (June 2026), prioritizing official docs + high-reputation creators, 2024–2026.
> Each module's own `RESOURCES.md` has the focused shortlist; this is the full deduped library.
> Legend: 📄 docs · 📝 article · 🎥 video/course · 💻 open-source repo · 🛠️ tool/registry

---

## Agent foundations

- 📝 **LLM Powered Autonomous Agents** — Lilian Weng (OpenAI). The canonical reference: planning, memory, tool use. https://lilianweng.github.io/posts/2023-06-23-agent/
- 🎥 **Agentic AI** (short course) — Andrew Ng / DeepLearning.AI. Practical multi-step agentic workflows. https://www.deeplearning.ai/courses/agentic-ai/
- 🎥 **AI Agents Course** (free, certified) — Hugging Face. smolagents + LlamaIndex + LangGraph, hands-on. https://huggingface.co/learn/agents-course
- 📝 **Building effective agents** — Anthropic. When to use agents, workflow vs agent patterns. https://www.anthropic.com/research/building-effective-agents
- 💻 **smolagents** — Hugging Face (~code-first, great for local LLMs, ~1k LOC). https://github.com/huggingface/smolagents

## Tool / function calling

- 📄 **Tool use with Claude** — Anthropic docs. The function-calling spec & loop. https://docs.claude.com/en/docs/agents-and-tools/tool-use/overview
- 📝 **Function Calling** — Prompt Engineering Guide. https://www.promptingguide.ai/applications/function_calling
- 📝 **ReAct Prompting** — Prompt Engineering Guide. Thought→Action→Observation. https://www.promptingguide.ai/techniques/react
- 📄 **Ollama tool calling** — how local models (Llama 3.1+) expose tools. https://ollama.com/blog/tool-support

## MCP (Model Context Protocol)

- 📄 **MCP Spec & Docs** — modelcontextprotocol.io. Architecture, primitives, transports. https://modelcontextprotocol.io/docs
- 📝 **Introducing the Model Context Protocol** — Anthropic announcement. https://www.anthropic.com/news/model-context-protocol
- 📄 **MCP on Claude Desktop** — official setup guide. https://modelcontextprotocol.io/quickstart/user
- 💻 **MCP Python SDK / FastMCP** — official, 23k★. https://github.com/modelcontextprotocol/python-sdk
- 💻 **MCP servers (reference impls)** — official, 87k★. Filesystem, Git, Fetch, Memory. https://github.com/modelcontextprotocol/servers
- 🎥 **MCP Course** (free) — Hugging Face. https://huggingface.co/learn/mcp-course
- 🎥 **MCP: Build Rich-Context AI Apps with Anthropic** — DeepLearning.AI. https://www.deeplearning.ai/short-courses/mcp-build-rich-context-ai-apps-with-anthropic/
- 📝 **The Guide to MCP I Never Had** — Composio. Three-layer architecture explained well. https://composio.dev/blog/the-guide-to-mcp-i-never-had
- 🛠️ **MCP registries** — official https://registry.modelcontextprotocol.io · glama.ai/mcp/servers · mcp.so

## Agent types & RAG

- 📄 **ChromaDB docs** — local vector DB. https://docs.trychroma.com/
- 📄 **nomic-embed-text via Ollama** — free local embeddings. https://ollama.com/library/nomic-embed-text
- 📝 **RAG vs AI Agents vs Agentic RAG** — DigitalOcean comparison. https://www.digitalocean.com/community/conceptual-articles/rag-ai-agents-agentic-rag-comparative-analysis
- 📝 **Agentic RAG: A Survey** — arXiv 2501.09136. https://arxiv.org/abs/2501.09136

## Multi-agent orchestration

- 📄 **LangGraph docs** — graph-based orchestration, state, routing. https://langchain-ai.github.io/langgraph/
- 📝 **Choosing the Right Multi-Agent Architecture** — LangChain. Supervisor vs handoff, with benchmarks. https://blog.langchain.com/choosing-the-right-multi-agent-architecture/
- 💻 **CrewAI** — role-playing multi-agent framework, 48k★. https://github.com/crewAIInc/crewAI
- 💻 **AG2 (AutoGen)** — conversational multi-agent framework. https://github.com/ag2ai/ag2
- 💻 **OpenAI Swarm** — minimal educational handoff framework. https://github.com/openai/swarm
- 📝 **How Agent Handoffs Work** — Towards Data Science. https://towardsdatascience.com/how-agent-handoffs-work-in-multi-agent-systems/

## A2A (Agent2Agent) protocol

- 📄 **A2A Spec** — a2a-protocol.org (Linux Foundation). Agent cards, discovery, delegation. https://a2a-protocol.org/latest/specification/
- 💻 **A2A reference repo** — a2aproject/A2A. https://github.com/a2aproject/A2A
- 📝 **Announcing the Agent2Agent Protocol** — Google Developers. https://developers.googleblog.com/en/a2a-a-new-era-of-agent-interoperability/

## Local-LLM agents & orchestration

- 📝 **Running LLMs Locally 2026** — Ollama / llama.cpp / LM Studio comparison. https://daily.dev/blog/running-llms-locally-ollama-llama-cpp-self-hosted-ai-developers/
- 💻 **Langroid** — local-first multi-agent framework (Ollama support). https://github.com/langroid/langroid
- 💻 **awesome-agent-orchestrators** — curated list of frameworks. https://github.com/andyrewlee/awesome-agent-orchestrators

## Gateway / mobile (M5)

- 📄 **python-telegram-bot** — docs. https://docs.python-telegram-bot.org/
- 📄 **discord.py** — docs. https://discordpy.readthedocs.io/

---

> Found something great while learning? Add it to the relevant module's `RESOURCES.md` and here.

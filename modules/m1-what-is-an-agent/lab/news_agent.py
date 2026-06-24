"""
news_agent.py — the Q5 change made real: generator.py's job, but as an AGENT.

In nk-agent/agent/generator.py the news is fetched by Python on EVERY run and
stuffed into the prompt — a fixed workflow. Here we hand the model a `search_news`
TOOL and let IT decide whether to call it. Same job, but now the model controls
the flow. That single difference is the leap from workflow -> agent.

Run it twice and watch the [step] lines:
    python news_agent.py "Propose today's Learning task. It's a quiet admin day."
    python news_agent.py "Propose today's Learning task tied to the latest AI news."

The first prompt usually answers WITHOUT searching; the second triggers search_news.
That choice is the model's, not ours — that's the whole point.

Zero dependencies (stdlib urllib). Defaults to qwen2.5:7b (tool-capable, already installed).
"""
from __future__ import annotations

import json
import os
import sys
import urllib.request

BASE_URL = os.environ.get("OLLAMA_BASE_URL", "http://localhost:11434")
MODEL = os.environ.get("OLLAMA_MODEL", "qwen2.5:7b")


# ---------------------------------------------------------------------------
# Tools the model MAY call. It decides when (or whether) to use them.
# ---------------------------------------------------------------------------
TOOLS = [
    {
        "type": "function",
        "function": {
            "name": "search_news",
            "description": (
                "Search recent AI / robotics news. Call this ONLY if today's task "
                "would genuinely be more relevant with current news. Skip it otherwise."
            ),
            "parameters": {
                "type": "object",
                "properties": {
                    "topic": {"type": "string", "description": "What to search for, e.g. 'AI agents'"}
                },
                "required": ["topic"],
            },
        },
    },
]


def search_news(topic: str) -> str:
    """
    Stubbed news source so the lab always runs offline.

    >>> To use the REAL pipeline, replace the body with nk-agent's tool:
            from mcp import web_search          # add nk-agent to sys.path first
            return web_search.search_ai_news()
        That's literally the seam where generator.py's pre-fetched news would
        instead become a model-callable tool.
    """
    canned = {
        "default": [
            "Anthropic ships new MCP features for connecting agents to tools",
            "Open-source local-LLM agents surge as Ollama adds better tool calling",
            "Humanoid robotics startups raise record funding this quarter",
        ],
    }
    headlines = canned["default"]
    return f"Top results for {topic!r}:\n" + "\n".join(f"- {h}" for h in headlines)


DISPATCH = {"search_news": lambda a: search_news(a.get("topic", "AI"))}


# ---------------------------------------------------------------------------
# Talk to Ollama's /api/chat endpoint — the one that supports tools.
# (Contrast: generator.py uses /api/generate, which can't do tools at all.)
# ---------------------------------------------------------------------------
def chat(messages: list[dict]) -> dict:
    payload = {"model": MODEL, "messages": messages, "tools": TOOLS, "stream": False}
    req = urllib.request.Request(
        f"{BASE_URL}/api/chat",
        data=json.dumps(payload).encode("utf-8"),
        headers={"Content-Type": "application/json"},
    )
    with urllib.request.urlopen(req, timeout=180) as resp:
        return json.loads(resp.read().decode("utf-8"))["message"]


def run(user_goal: str, max_steps: int = 5) -> str:
    messages = [
        {
            "role": "system",
            "content": (
                "You are NK//AGENT. Propose exactly ONE concrete Learning-pillar task for today, "
                "tied to NK's goal of becoming an AI/agents consultant. You have a search_news tool — "
                "decide for yourself whether current news would make the task better. "
                "If you don't need it, just answer. End with the task on its own line prefixed 'TASK: '."
            ),
        },
        {"role": "user", "content": user_goal},
    ]

    for step in range(1, max_steps + 1):
        msg = chat(messages)
        messages.append(msg)

        tool_calls = msg.get("tool_calls") or []
        if not tool_calls:
            return msg.get("content", "").strip()

        for call in tool_calls:
            fn = call["function"]
            name = fn["name"]
            args = fn.get("arguments", {})
            if isinstance(args, str):
                args = json.loads(args or "{}")
            print(f"  [step {step}] model CHOSE to call {name}({args})")
            result = DISPATCH.get(name, lambda a: f"ERROR: unknown tool {name}")(args)
            print(f"  [step {step}] tool result fed back ({len(result)} chars)")
            messages.append({"role": "tool", "name": name, "content": result})

    return "(stopped: hit max_steps)"


if __name__ == "__main__":
    goal = " ".join(sys.argv[1:]) or "Propose today's Learning task."
    print(f"Goal : {goal}\nModel: {MODEL} @ {BASE_URL}\n")
    print("(watch whether the model decides to search — that decision is the 'agent' part)\n")
    answer = run(goal)
    print(f"\nResult:\n{answer}")

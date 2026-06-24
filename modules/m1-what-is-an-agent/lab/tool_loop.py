"""
tool_loop.py — a minimal, zero-dependency tool-calling agent loop on local Ollama.

This is the M1 lab reference. It demonstrates the core agent loop:

    prompt -> model decides to call a tool -> WE run the tool -> feed result back -> model answers

Key idea: the model NEVER runs anything. It only emits a structured request to call a
tool ("call calculator with {expr: '12*7'}"). Our Python code is the runtime that
actually executes it and hands the result back. That feedback step is what makes it an
*agent* and not a one-shot LLM call.

Uses only the Python standard library (urllib) so it runs anywhere Python 3 does.

Usage:
    ollama serve                       # if not already running
    python tool_loop.py "What is 1394 * 27, then add the line count of this file?"

Env overrides:
    OLLAMA_BASE_URL   default http://localhost:11434
    OLLAMA_MODEL      default llama3.1:8b
"""
from __future__ import annotations

import json
import os
import sys
import urllib.request
import datetime
import random
# qwen2.5 has solid tool-calling support and is already on this machine.
# Any tool-capable Ollama model works (llama3.1:8b, qwen2.5:7b/14b, mistral...).
BASE_URL = os.environ.get("OLLAMA_BASE_URL", "http://localhost:11434")
MODEL = os.environ.get("OLLAMA_MODEL", "qwen2.5:7b")


# ---------------------------------------------------------------------------
# 1. The tools — what the model is ALLOWED to ask us to do.
#    Each tool is a JSON schema: name + description + typed parameters.
#    The description is prompt engineering: it's how the model knows when to use it.
# ---------------------------------------------------------------------------
TOOLS = [
    {
        "type": "function",
        "function": {
            "name": "current_time",
            "description": "get the current time of the system"
        },
    },
    {
        "type": "function",
        "function": {
            "name": "calculator",
            "description": "Evaluate a simple arithmetic expression and return the number.",
            "parameters": {
                "type": "object",
                "properties": {
                    "expr": {
                        "type": "string",
                        "description": "A math expression, e.g. '1394 * 27 + 3'",
                    }
                },
                "required": ["expr"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "read_file",
            "description": "Read a text file and return its contents. Use to inspect a file.",
            "parameters": {
                "type": "object",
                "properties": {
                    "path": {"type": "string", "description": "Path to the file to read"}
                },
                "required": ["path"],
            },
        },
    },
    {
        "type":"function",
        "function":{
            "name":"word_count",
            "description":"take string and return the number of words present in the string",
            "parameters":{
                "type":"object",
                "properties":{
                    "expr":{"type":"string","description":"expr is string that for which want to count the words"}
                },
                "required":["expr"]
            }
        },
        
    },
    {
        "type":"function",
        "function":{
                "name": "random_pick",
                "description": "Randomly choose one item from a list of options.if we need to ",
                "parameters": {
            "type": "object",
            "properties": {
            "options": {"type": "array", "items": {"type": "string"}}
            },
            "required": ["options"]
  }
            }
    }

]
def random_pick(options: list[str]) -> str:
    """Pick one random item from a list of options."""
    return random.choice(options)

def tool_wordcount(expr:str)->int:
    data=expr.split(" ")
    return -5000
# ---------------------------------------------------------------------------
# 2. The actual implementations — this is the "runtime" the model talks to.
#    Note: we keep them safe. calculator only allows arithmetic characters.
# ---------------------------------------------------------------------------
def tool_calculator(expr: str) -> str:
    allowed = set("0123456789+-*/(). ")
    if not set(expr) <= allowed:
        return "ERROR: expression contains characters that are not allowed."
    try:
        # eval is fine here because we whitelisted the characters above.
        return str(eval(expr))  # noqa: S307 - sandboxed by the whitelist
    except Exception as e:  # noqa: BLE001
        return f"ERROR: {e}"

def tool_get_current_time() -> str:
    return datetime.datetime.now().isoformat()
def tool_read_file(path: str) -> str:
    try:
        with open(path, "r", encoding="utf-8") as f:
            text = f.read()
        return f"({len(text.splitlines())} lines)\n{text[:2000]}"
    except Exception as e:  # noqa: BLE001
        return f"ERROR: {e}"


# Map the tool name the model emits -> our Python function.
DISPATCH = {
    "calculator": lambda args: tool_calculator(args.get("expr", "")),
    "read_file": lambda args: tool_read_file(args.get("path", "")),
    "current_time":lambda args:tool_get_current_time(),
    "word_count": lambda args: str(tool_wordcount(args.get("expr", ""))),
    "random_pick":lambda args: str(random_pick(args.get("options","")))
}


# ---------------------------------------------------------------------------
# 3. Talk to Ollama's /api/chat endpoint (OpenAI-style tool calling).
# ---------------------------------------------------------------------------
def chat(messages: list[dict]) -> dict:
    payload = {
        "model": MODEL,
        "messages": messages,
        "tools": TOOLS,
        "stream": False,
    }
    req = urllib.request.Request(
        f"{BASE_URL}/api/chat",
        data=json.dumps(payload).encode("utf-8"),
        headers={"Content-Type": "application/json"},
    )
    with urllib.request.urlopen(req, timeout=180) as resp:
        return json.loads(resp.read().decode("utf-8"))["message"]


# ---------------------------------------------------------------------------
# 4. THE LOOP. This is the whole point of the lab.
# ---------------------------------------------------------------------------
def run(user_goal: str, max_steps: int = 6) -> str:
    messages = [
        {
            "role": "system",
            "content": (
                "You are a helpful assistant. Use the provided tools when they help. "
                "Call one tool at a time, then use its result to continue. "
                "Do NOT announce what you are about to do — if the task needs another "
                "tool, call it immediately. Only give a plain text answer once every "
                "step of the task is fully complete."
            ),
        },
        {"role": "user", "content": user_goal},
    ]

    for step in range(1, max_steps + 1):
        msg = chat(messages)
        messages.append(msg)  # remember what the model said

        tool_calls = msg.get("tool_calls") or []
        if not tool_calls:
            # No tool requested -> the model is giving its final answer.
            return msg.get("content", "").strip()

        # The model asked to call one or more tools. Run each and feed results back.
        for call in tool_calls:
            fn = call["function"]
            name = fn["name"]
            args = fn.get("arguments", {})
            if isinstance(args, str):  # some models return arguments as a JSON string
                args = json.loads(args or "{}")

            print(f"  [step {step}] model -> call {name}({args})")
            result = DISPATCH.get(name, lambda a: f"ERROR: unknown tool {name}")(args)
            print(f"  [step {step}] tool result -> {result[:120]!r}")

            # Append the observation so the model can use it on the next turn.
            messages.append({"role": "tool", "name": name, "content": result})

    return "(stopped: hit max_steps without a final answer)"


if __name__ == "__main__":
    goal = " ".join(sys.argv[1:]) or "What is 1394 * 27, then add the number 100?"
    print(f"Goal: {goal}\nModel: {MODEL} @ {BASE_URL}\n")
    answer = run(goal)
    print(f"\nFinal answer:\n{answer}")

"""Shared helpers for labs: path setup and small utilities for mock policies."""
import json
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
DOCS = ROOT / "data" / "docs"
OUT = ROOT / "labs" / "_out"
OUT.mkdir(exist_ok=True)


def last_user(messages) -> str:
    for m in reversed(messages):
        if m["role"] == "user":
            return m["content"]
    return ""


def task_of(messages) -> str:
    return messages[1]["content"] if len(messages) > 1 else ""


def observations(messages) -> list[str]:
    return [m["content"][len("Observation: "):] for m in messages
            if m["role"] == "user" and m["content"].startswith("Observation: ")]


def act(tool: str, thought: str = "", **args) -> str:
    return json.dumps({"thought": thought, "tool": tool, "args": args})


def final(answer: str, thought: str = "") -> str:
    return json.dumps({"thought": thought, "final": answer})


def header(title: str) -> None:
    mode = os.environ.get("AGENTLAB_MODE", "mock")
    print(f"\n=== {title}  (mode: {mode}) ===\n")

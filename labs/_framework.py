"""Shared setup for the L19 framework labs. These labs are optional: if a framework is not
installed they print how to install it and exit cleanly, so the core course stays dependency-free.

Modes:
  default            build the agent objects only (checks your install and wiring, no model call)
  AGENTLAB_MODE=real run the same task against your model (same env vars as the rest of the course)
"""
import os
import sys

from _common import header  # noqa: F401  (re-exported for labs)

REAL = os.environ.get("AGENTLAB_MODE", "mock") == "real"
BASE_URL = os.environ.get("AGENTLAB_BASE_URL", "http://localhost:11434/v1")
MODEL = os.environ.get("AGENTLAB_MODEL", "qwen3:4b")
API_KEY = os.environ.get("AGENTLAB_API_KEY") or "not-needed-for-local"   # never printed

TASK = "How much do 250 widgets cost? Use the tools."
SYSTEM = "You are a careful pricing assistant. Use get_price, then calculator. Answer in one sentence."
PRICES = {"widget": 4.20, "gadget": 12.50, "doohickey": 0.99}


def price_of(product: str) -> str:
    return str(PRICES.get(product.lower(), f"unknown product '{product}'"))


def calc(expression: str) -> str:
    if not set(expression) <= set("0123456789+-*/(). %"):
        return "Error: only numbers and + - * / ( ) % are allowed"
    return str(eval(expression, {"__builtins__": {}}, {}))  # noqa: S307 (input is filtered)


def missing(pip_names: str) -> None:
    print(f"Not installed. To run this lab:\n  pip install {pip_names}\n(Optional lab: the core course needs no frameworks.)")
    sys.exit(0)


def built(what: str) -> None:
    print(f"Built {what} without calling a model (your install works).")
    print("Run it for real:  AGENTLAB_MODE=real python labs/" + os.path.basename(sys.argv[0]))

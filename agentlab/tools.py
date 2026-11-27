"""Tools: a name, a description the model reads, typed parameters, and a Python function.

Errors are returned as text the model can act on, never raised into the loop.
"""
from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, Callable

TYPES = {"str": str, "int": int, "float": (int, float), "bool": bool, "list": list, "dict": dict}


@dataclass
class Tool:
    name: str
    description: str
    params: dict[str, str]            # name -> type name ("str", "int", ...)
    fn: Callable[..., Any]
    risky: bool = False               # risky tools need approval (see guard.py)
    required: list[str] = field(default_factory=list)

    def signature(self) -> str:
        args = ", ".join(f"{k}: {v}" for k, v in self.params.items())
        flag = "  [needs approval]" if self.risky else ""
        return f"- {self.name}({args}): {self.description}{flag}"


class ToolRegistry:
    def __init__(self, tools: list[Tool] | None = None) -> None:
        self.tools: dict[str, Tool] = {}
        for t in tools or []:
            self.add(t)

    def add(self, tool: Tool) -> None:
        if not tool.required:
            tool.required = list(tool.params)
        self.tools[tool.name] = tool

    def describe(self) -> str:
        return "\n".join(t.signature() for t in self.tools.values())

    def validate(self, name: str, args: dict) -> str | None:
        if name not in self.tools:
            return f"Error: unknown tool '{name}'. Available: {', '.join(self.tools)}."
        tool = self.tools[name]
        missing = [p for p in tool.required if p not in args]
        if missing:
            return f"Error: {name} is missing argument(s) {missing}. Signature: {tool.signature()}"
        for k, v in args.items():
            want = TYPES.get(tool.params.get(k, ""), object)
            if k not in tool.params:
                return f"Error: {name} has no argument '{k}'. Signature: {tool.signature()}"
            if not isinstance(v, want):
                return f"Error: argument '{k}' of {name} must be {tool.params[k]}, got {type(v).__name__}."
        return None

    def call(self, name: str, args: dict) -> str:
        err = self.validate(name, args)
        if err:
            return err
        try:
            return str(self.tools[name].fn(**args))
        except Exception as e:  # the model should see a readable error, the loop should not crash
            return f"Error: {name} failed: {type(e).__name__}: {e}"


# ---- a few standard tools used across labs -------------------------------------------

def _calc(expression: str) -> str:
    allowed = set("0123456789+-*/(). %")
    if not set(expression) <= allowed:
        raise ValueError("only numbers and + - * / ( ) % are allowed")
    return str(eval(expression, {"__builtins__": {}}, {}))  # noqa: S307 (input is filtered)


calculator = Tool("calculator", "Evaluate an arithmetic expression, e.g. '23*17+4'.", {"expression": "str"}, _calc)

"""A trace is the agent's flight recorder: one event per LLM call, tool call or decision."""
from __future__ import annotations

import json
import time
from pathlib import Path


class Trace:
    def __init__(self) -> None:
        self.events: list[dict] = []
        self.t0 = time.time()

    def add(self, kind: str, **data) -> None:
        self.events.append({"t": round(time.time() - self.t0, 4), "kind": kind, **data})

    def count(self, kind: str) -> int:
        return sum(1 for e in self.events if e["kind"] == kind)

    def save(self, path: str | Path) -> None:
        Path(path).parent.mkdir(parents=True, exist_ok=True)
        with open(path, "w") as f:
            for e in self.events:
                f.write(json.dumps(e) + "\n")

    def show(self, width: int = 100) -> None:
        for e in self.events:
            body = {k: v for k, v in e.items() if k not in ("t", "kind")}
            print(f"  [{e['kind']:<10}] {json.dumps(body)[:width]}")

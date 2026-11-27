"""Save and resume an agent mid-task. Idempotency keys stop side effects running twice."""
from __future__ import annotations

import hashlib
import json
from dataclasses import asdict
from pathlib import Path

from .agent import AgentState


def save(state: AgentState, path: str | Path) -> None:
    Path(path).parent.mkdir(parents=True, exist_ok=True)
    tmp = Path(str(path) + ".tmp")
    tmp.write_text(json.dumps(asdict(state)))
    tmp.replace(path)  # atomic: a crash never leaves a half-written checkpoint


def load(path: str | Path) -> AgentState | None:
    p = Path(path)
    if not p.exists():
        return None
    return AgentState(**json.loads(p.read_text()))


def idempotency_key(tool: str, args: dict) -> str:
    return hashlib.sha256((tool + json.dumps(args, sort_keys=True)).encode()).hexdigest()[:16]


class SideEffectLedger:
    """Remembers which side-effecting calls already ran, across restarts."""

    def __init__(self, path: str | Path) -> None:
        self.path = Path(path)
        self.done: set[str] = set(self.path.read_text().split()) if self.path.exists() else set()

    def seen(self, key: str) -> bool:
        return key in self.done

    def mark(self, key: str) -> None:
        self.done.add(key)
        self.path.parent.mkdir(parents=True, exist_ok=True)
        self.path.write_text("\n".join(sorted(self.done)))

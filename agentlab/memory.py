"""Long-term memory: a JSONL file of notes the agent can write and search later.

kind: "episodic" (what happened), "semantic" (facts), "procedural" (how to do things / skills).
"""
from __future__ import annotations

import json
from pathlib import Path

from .retrieval import BM25


class Memory:
    def __init__(self, path: str | Path) -> None:
        self.path = Path(path)
        self.path.parent.mkdir(parents=True, exist_ok=True)
        self.items: list[dict] = []
        if self.path.exists():
            self.items = [json.loads(line) for line in self.path.read_text().splitlines() if line.strip()]

    def add(self, text: str, kind: str = "episodic", **meta) -> None:
        item = {"text": text, "kind": kind, "uses": 0, "wins": 0, **meta}
        self.items.append(item)
        self._save()

    def search(self, query: str, k: int = 3, kind: str | None = None) -> list[dict]:
        pool = [m for m in self.items if kind is None or m["kind"] == kind]
        if not pool:
            return []
        hits = BM25([m["text"] for m in pool]).search(query, k)
        return [pool[i] for i, _ in hits]

    def record_use(self, item: dict, success: bool) -> None:
        item["uses"] += 1
        item["wins"] += int(success)
        self._save()

    def prune(self, min_uses: int = 3, min_win_rate: float = 0.5) -> list[dict]:
        """Delete items that were used enough times and mostly did not help."""
        bad = [m for m in self.items if m["uses"] >= min_uses and m["wins"] / m["uses"] < min_win_rate]
        self.items = [m for m in self.items if m not in bad]
        self._save()
        return bad

    def _save(self) -> None:
        self.path.write_text("".join(json.dumps(m) + "\n" for m in self.items))

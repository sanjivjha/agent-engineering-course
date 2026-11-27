"""BM25 keyword search in pure Python: enough to learn retrieval without a vector database."""
from __future__ import annotations

import math
import re
from collections import Counter
from pathlib import Path


def tokenize(text: str) -> list[str]:
    return re.findall(r"[a-z0-9]+", text.lower())


class BM25:
    def __init__(self, docs: list[str], k1: float = 1.5, b: float = 0.75) -> None:
        self.docs = docs
        self.toks = [tokenize(d) for d in docs]
        self.avg = sum(len(t) for t in self.toks) / max(1, len(self.toks))
        self.df = Counter(w for t in self.toks for w in set(t))
        self.k1, self.b, self.n = k1, b, len(docs)

    def score(self, query: str, i: int) -> float:
        tf = Counter(self.toks[i])
        s = 0.0
        for w in tokenize(query):
            if w not in tf:
                continue
            idf = math.log(1 + (self.n - self.df[w] + 0.5) / (self.df[w] + 0.5))
            s += idf * tf[w] * (self.k1 + 1) / (tf[w] + self.k1 * (1 - self.b + self.b * len(self.toks[i]) / self.avg))
        return s

    def search(self, query: str, k: int = 3) -> list[tuple[int, float]]:
        scored = [(i, self.score(query, i)) for i in range(self.n)]
        return [x for x in sorted(scored, key=lambda x: -x[1])[:k] if x[1] > 0]


def load_chunks(folder: str | Path, size: int = 400) -> list[tuple[str, str]]:
    """Split every .md/.txt file into ~size-character chunks. Returns (source, text) pairs."""
    out = []
    for p in sorted(Path(folder).glob("**/*")):
        if p.suffix.lower() in (".md", ".txt"):
            text = p.read_text(encoding="utf-8", errors="ignore")
            paras, buf = text.split("\n\n"), ""
            for para in paras:
                if len(buf) + len(para) > size and buf:
                    out.append((p.name, buf.strip()))
                    buf = ""
                buf += para + "\n\n"
            if buf.strip():
                out.append((p.name, buf.strip()))
    return out

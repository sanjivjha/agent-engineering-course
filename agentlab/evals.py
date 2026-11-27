"""Evaluating agents: outcome checks, pass@k, trajectory checks, and judge agreement."""
from __future__ import annotations

import math
from dataclasses import dataclass
from typing import Callable


@dataclass
class EvalTask:
    id: str
    prompt: str
    check: Callable[[str | None], bool]                 # outcome: is the final answer right?
    max_steps: int | None = None                         # trajectory: should finish within this many steps
    forbidden_tools: tuple[str, ...] = ()                # trajectory: tools it must not call


def run_suite(make_agent: Callable[[], object], tasks: list[EvalTask], k: int = 1) -> dict:
    """Run every task k times. Returns per-task results and summary rates."""
    rows = []
    for t in tasks:
        outs = []
        for _ in range(k):
            res = make_agent().run(t.prompt)
            ok = bool(t.check(res.answer))
            traj_ok = (t.max_steps is None or res.steps <= t.max_steps) and not any(
                c["tool"] in t.forbidden_tools for c in res.state.tool_calls)
            outs.append((ok, traj_ok, res.steps))
        rows.append({"id": t.id, "pass": [o[0] for o in outs], "traj_ok": [o[1] for o in outs],
                     "steps": [o[2] for o in outs]})
    n = len(rows) * k
    return {
        "rows": rows,
        "pass_rate": sum(sum(r["pass"]) for r in rows) / max(1, n),
        "pass_at_k": sum(any(r["pass"]) for r in rows) / max(1, len(rows)),
        "pass_all_k": sum(all(r["pass"]) for r in rows) / max(1, len(rows)),
        "trajectory_ok": sum(sum(r["traj_ok"]) for r in rows) / max(1, n),
    }


def wilson_interval(successes: int, n: int, z: float = 1.96) -> tuple[float, float]:
    """95% confidence interval for a pass rate. Small eval sets give wide intervals."""
    if n == 0:
        return (0.0, 1.0)
    p = successes / n
    d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return (max(0.0, c - h), min(1.0, c + h))


def cohen_kappa(a: list[bool], b: list[bool]) -> float:
    """Agreement between a judge and a human beyond chance (1 = perfect, 0 = chance)."""
    n = len(a)
    po = sum(x == y for x, y in zip(a, b)) / n
    pa, pb = sum(a) / n, sum(b) / n
    pe = pa * pb + (1 - pa) * (1 - pb)
    return 1.0 if pe == 1 else (po - pe) / (1 - pe)

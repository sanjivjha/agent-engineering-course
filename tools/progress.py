#!/usr/bin/env python3
"""Show progress from TRACKER.md (or another tracker file): python3 tools/progress.py [path]"""
import re
import sys
from pathlib import Path

path = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parent.parent / "TRACKER.md"
level, stats = None, {}
for line in path.read_text().splitlines():
    if line.startswith("## ") and "Notes" not in line:
        level = line[3:].strip()
        stats[level] = [0, 0]
    m = re.match(r"\s*- \[( |x|X)\]", line)
    if m and level:
        stats[level][1] += 1
        stats[level][0] += m.group(1).lower() == "x"

done = sum(d for d, _ in stats.values())
total = sum(t for _, t in stats.values())
for name, (d, t) in stats.items():
    bar = "#" * round(20 * d / t) + "." * (20 - round(20 * d / t)) if t else ""
    print(f"{name:<34} [{bar}] {d:>2}/{t}")
print(f"\nOverall: {done}/{total} ({100 * done / max(1, total):.0f}%)")

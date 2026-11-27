#!/usr/bin/env python3
"""Run every lab in mock mode and report pass/fail. Used as the course's smoke test."""
import os
import subprocess
import sys
from pathlib import Path

labs = sorted((Path(__file__).resolve().parent.parent / "labs").glob("l[0-9][0-9]*_*.py"))
env = {**os.environ, "AGENTLAB_MODE": "mock"}
failed = []
for lab in labs:
    r = subprocess.run([sys.executable, str(lab)], cwd=lab.parent, env=env, capture_output=True, text=True, timeout=120)
    status = "ok" if r.returncode == 0 else "FAIL"
    print(f"{status:<5} {lab.name}")
    if r.returncode:
        failed.append(lab.name)
        print(r.stderr[-800:])
print(f"\n{len(labs) - len(failed)}/{len(labs)} labs passed")
sys.exit(1 if failed else 0)

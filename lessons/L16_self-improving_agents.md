# L16: Self-improving agents

**Level:** 6 Advanced · **Time:** 1 h · **Lab:** [`labs/l16_self_improving.py`](../labs/l16_self_improving.py)

## Why it matters

Agents can get better from experience without retraining: by writing lessons, keeping skills, and tuning their own harness. This is the newest and least settled area.

## Key ideas

- Reflection (Reflexion): after a failure, write a lesson; retrieve it next time.
- Skill libraries (Voyager): save working procedures as reusable skills; retrieve by task.
- Curation matters: recent work finds deleting unused skills beats piling them up. Use ablation to test each one.
- Harness self-tuning (Harness², CoEvoBench, CompoundingKernel): agents propose changes to their own prompts, tools and context policy, kept only if evals improve.
- Safety: improvements must pass the same evals and guardrails; keep versions and roll back. Memory changes are easier to audit than weight changes.
- Beware: a self-improving loop optimises whatever you measure, including loopholes in the measure.

## Run the lab

```bash
python labs/l16_self_improving.py                       # mock mode, no key
AGENTLAB_MODE=real python labs/l16_self_improving.py   # your model (see README)
```

## Exercises

1. Add a second task family (time zones) with its own lesson.
2. Add a harmful skill that changes answers, and show ablation catches it.
3. Version the skill file (v1, v2) and add a rollback command.

## Read

- [Reflexion (arXiv 2303.11366)](https://arxiv.org/abs/2303.11366)
- [Voyager: skill library (arXiv 2305.16291)](https://arxiv.org/abs/2305.16291)
- [CoEvoBench (arXiv 2611.27116)](https://arxiv.org/abs/2611.27116)
- [Autoresearch harness (arXiv 2611.28244)](https://arxiv.org/abs/2611.28244)

## Check yourself

1. What changes in a memory-based self-improving agent?
2. Why ablate skills?
3. What can go wrong when an agent tunes itself?
4. Why prefer memory changes over weight changes for safety?

When you can answer these without notes, tick L16 in [TRACKER.md](../TRACKER.md).

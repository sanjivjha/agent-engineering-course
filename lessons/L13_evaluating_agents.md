# L13: Evaluating agents

**Level:** 5 Quality and operations · **Time:** 1 h · **Lab:** [`labs/l13_evals.py`](../labs/l13_evals.py)

## Why it matters

Without evals you cannot tell if a change helped. Agents are non-deterministic, so one good demo proves little.

## Key ideas

- Outcome evals: is the final answer right? Prefer checks you can run (tests, SQL execution, exact values).
- Trajectory evals: did it take a sensible path (step count, forbidden tools, cost)?
- Run each task several times. pass@k (any success) flatters; pass^k (all succeed) is what users feel (τ-bench).
- Small eval sets have wide confidence intervals: 20 tasks cannot show a 5-point gain.
- LLM judges need calibration against human labels (agreement beyond chance, e.g. Cohen's kappa).
- Agents doing analysis can run correct code but choose the wrong statistical test; check the method, not just the code.

## Run the lab

```bash
python labs/l13_evals.py                       # mock mode, no key
AGENTLAB_MODE=real python labs/l13_evals.py   # your model (see README)
```

## Exercises

1. Grow the suite to 30 tasks and see the interval shrink.
2. Add a cost-per-task column and a trajectory check for max cost.
3. Label 20 real answers yourself and measure a real LLM judge's kappa.

## Read

- [Hamel Husain: Your AI product needs evals](https://hamel.dev/blog/posts/evals/)
- [τ-bench and pass^k (arXiv 2406.12045)](https://arxiv.org/abs/2406.12045)
- [Fisher-R1: hypothesis testing agents (arXiv 2608.07437)](https://arxiv.org/abs/2608.07437)

## Check yourself

1. pass@k vs pass^k?
2. Why is n=20 rarely enough?
3. How do you know a judge is good?
4. Outcome vs trajectory eval?

When you can answer these without notes, tick L13 in [TRACKER.md](../TRACKER.md).

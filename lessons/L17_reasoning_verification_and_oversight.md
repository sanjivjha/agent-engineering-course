# L17: Reasoning, verification and oversight

**Level:** 6 Advanced · **Time:** 1 h · **Lab:** [`labs/l17_verify_loop.py`](../labs/l17_verify_loop.py)

## Why it matters

Reasoning models think longer; some reasoning may happen inside the layers without visible text. The safest progress comes where answers can be verified.

## Key ideas

- Reasoning models spend extra tokens on hidden or visible chain-of-thought; more thinking helps on hard, checkable tasks.
- Chain-of-thought is not always faithful: the stated reasons may not be the real ones. Latent reasoning research shows models can do multi-step reasoning with no trace.
- So oversight should rest on actions and outcomes (L11, L13), not only on reading the model's reasoning.
- Generate-and-verify: a proposer suggests, an exact verifier scores; this drove AI results in maths, algorithms and code (AlphaEvolve-style).
- Simple search baselines are often competitive; the verifier and the problem framing matter most.
- Where no verifier exists, be careful about any claim of 'better'.

## Run the lab

```bash
python labs/l17_verify_loop.py                       # mock mode, no key
AGENTLAB_MODE=real python labs/l17_verify_loop.py   # your model (see README)
```

## Exercises

1. Try 10 points instead of 8 and compare with published values.
2. Replace the random proposer with a real model proposing moves (real mode) and compare cost vs progress.
3. Write a verifier for a small coding task (unit tests) and use the same loop.

## Read

- [AlphaEvolve (arXiv 2506.13131)](https://arxiv.org/abs/2506.13131)
- [Simple baselines vs code evolution (arXiv 2602.16805)](https://arxiv.org/abs/2602.16805)
- [Latent reasoning without a trace (arXiv 2611.31015)](https://arxiv.org/abs/2611.31015)

## Check yourself

1. Why can't we rely on reading chain-of-thought for oversight?
2. What makes generate-and-verify work?
3. What did simple-baseline studies find?
4. Give a task with a good verifier and one without.

When you can answer these without notes, tick L17 in [TRACKER.md](../TRACKER.md).

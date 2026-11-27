# L10: State, checkpoints and resume

**Level:** 4 Harness engineering · **Time:** 45 min · **Lab:** [`labs/l10_checkpoint.py`](../labs/l10_checkpoint.py)

## Why it matters

Long tasks crash: timeouts, rate limits, deploys. Restarting from zero wastes money and can repeat side effects (two emails, two payments).

## Key ideas

- Checkpoint the agent state (messages, step, tool calls) after each step, atomically.
- Resume loads the checkpoint and continues the loop.
- Side effects need idempotency keys: a ledger of what already ran, keyed by tool + arguments.
- Separate read-only tools (safe to replay) from side-effecting ones (never replay blindly).
- Durable execution engines (workflow systems) do this at scale; the idea is the same.

## Run the lab

```bash
python labs/l10_checkpoint.py                       # mock mode, no key
AGENTLAB_MODE=real python labs/l10_checkpoint.py   # your model (see README)
```

## Exercises

1. Crash at a random step (seeded) 20 times and confirm exactly one email each time.
2. Add a 'charge_card' tool with the same protection.
3. Store checkpoints per task id so several tasks can resume independently.

## Read

- [Anthropic: Building effective agents (on long-running agents)](https://www.anthropic.com/engineering/building-effective-agents)

## Check yourself

1. What must a checkpoint contain?
2. Why write checkpoints atomically?
3. What is an idempotency key?
4. Which tools are safe to replay?

When you can answer these without notes, tick L10 in [TRACKER.md](../TRACKER.md).

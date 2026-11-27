# L05: Workflows before agents

**Level:** 2 The agent loop · **Time:** 45 min · **Lab:** [`labs/l05_workflow_patterns.py`](../labs/l05_workflow_patterns.py)

## Why it matters

Many 'agent' problems are better solved with a fixed workflow: cheaper, faster, testable.

## Key ideas

- Prompt chain: step outputs feed the next step; add checks between steps.
- Router: classify, then send to a specialised prompt or model.
- Parallel: split independent work (sectioning) or ask several times and vote.
- Orchestrator-workers: a model splits work it cannot plan in advance (the bridge to agents, L15).
- Evaluator-optimizer: generate, critique against criteria, revise; cap the rounds.
- Rule: start with the simplest pattern that works; add autonomy only when it buys accuracy you can measure.

## Run the lab

```bash
python labs/l05_workflow_patterns.py                       # mock mode, no key
AGENTLAB_MODE=real python labs/l05_workflow_patterns.py   # your model (see README)
```

## Exercises

1. Add a 'refund' route to the router.
2. Make the parallel step a real concurrent call (threads) in real mode and time it.
3. Turn the evaluator-optimizer into a function you can reuse.

## Read

- [Anthropic: Building effective agents (patterns)](https://www.anthropic.com/engineering/building-effective-agents)
- [OpenAI: A practical guide to building agents (PDF)](https://cdn.openai.com/business-guides-and-resources/a-practical-guide-to-building-agents.pdf)

## Check yourself

1. When is a router better than an agent?
2. What does the evaluator need to be useful?
3. Why cap evaluator rounds?
4. Which pattern is closest to an agent?

When you can answer these without notes, tick L05 in [TRACKER.md](../TRACKER.md).

# L14: Observability and cost

**Level:** 5 Quality and operations · **Time:** 45 min · **Lab:** [`labs/l14_cost_observability.py`](../labs/l14_cost_observability.py)

## Why it matters

The real cost of an agent is per successful task, not per token. And the model is often not where the time goes.

## Key ideas

- Trace everything: LLM calls (tokens, latency), tool calls (args, result size, latency), decisions, errors.
- Cost per successful task = cost per attempt ÷ success rate. A cheaper model that fails more can cost more.
- In coding agents, tool time (builds, tests) can be a third to two thirds of the run; a faster model won't fix that.
- Watch for loops, retries and context growth: the three usual cost explosions.
- Export traces in a standard format (OpenTelemetry) so ops tools can read them.

## Run the lab

```bash
python labs/l14_cost_observability.py                       # mock mode, no key
AGENTLAB_MODE=real python labs/l14_cost_observability.py   # your model (see README)
```

## Exercises

1. Make run_tests 10× slower and see the share move.
2. Add a cheaper model with 40% success and compare cost per success.
3. Write a script that finds the most expensive step type across traces.

## Read

- [OpenTelemetry GenAI semantic conventions](https://opentelemetry.io/docs/specs/semconv/gen-ai/)

## Check yourself

1. Why cost per successful task?
2. What are three common cost explosions?
3. If tools take 60% of time, what do you optimise?
4. What should a trace record for a tool call?

When you can answer these without notes, tick L14 in [TRACKER.md](../TRACKER.md).

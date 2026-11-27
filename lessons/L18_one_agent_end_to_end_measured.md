# L18: One agent, end to end, measured

**Level:** Capstone · **Time:** 1 day · **Lab:** [`labs/l18_capstone_template.py`](../labs/l18_capstone_template.py)

## Why it matters

Put it together once, properly. A small agent with real evals beats a big demo.

## Key ideas

- Pick one real task you care about (e.g. a policy Q&A assistant, a log triage agent, a code-review helper).
- Must have: loop with limits; least-privilege tools; context strategy; checkpoint for long runs; guardrails on risky actions; 20+ task eval with confidence interval; cost per successful task; one injection test.
- Write a one-page README: task, design, results with numbers, failures, what you would do next.

## Run the lab

```bash
python labs/l18_capstone_template.py                       # mock mode, no key
AGENTLAB_MODE=real python labs/l18_capstone_template.py   # your model (see README)
```

## Exercises

1. Start from the template and replace the mock with real mode once the harness works.
2. Add a CI command that runs your eval and fails below a threshold.
3. Share the repo and ask someone to break it.

## Read

- [Anthropic: Building effective agents (re-read before designing)](https://www.anthropic.com/engineering/building-effective-agents)

## Check yourself

1. What is your cost per successful task?
2. What failed most, and why?
3. Which guardrail fired, and was it right?
4. What would you change first?

When you can answer these without notes, tick L18 in [TRACKER.md](../TRACKER.md).

# L15: Multi-agent systems and sub-agents

**Level:** 6 Advanced · **Time:** 1 h · **Lab:** [`labs/l15_multi_agent.py`](../labs/l15_multi_agent.py)

## Why it matters

Sub-agents keep contexts small and let work run in parallel. Multi-agent systems also multiply cost and error.

## Key ideas

- Orchestrator-workers: a lead agent splits the task and delegates; each worker starts with a fresh context and returns only a result.
- Benefits: smaller contexts, parallelism, specialised prompts and tools per role.
- Costs: more calls (often several times the tokens), hand-off losses, errors compounding across steps.
- Hand-offs must carry the goal, constraints, what is already known, and the expected output format.
- Use multi-agent when sub-tasks are truly independent and the value justifies the tokens.

## Run the lab

```bash
python labs/l15_multi_agent.py                       # mock mode, no key
AGENTLAB_MODE=real python labs/l15_multi_agent.py   # your model (see README)
```

## Exercises

1. Run the three researchers in parallel threads (real mode) and time it.
2. Give one researcher a wrong answer and see if the orchestrator catches it; add a verifier worker.
3. Measure total tokens: orchestrator + workers vs one agent.

## Read

- [Anthropic: Building effective agents (orchestrator-workers)](https://www.anthropic.com/engineering/building-effective-agents)
- [smolagents (multi-agent examples)](https://github.com/huggingface/smolagents)

## Check yourself

1. What does a sub-agent return?
2. Name two costs of multi-agent systems.
3. What must a hand-off contain?
4. When is one agent better?

When you can answer these without notes, tick L15 in [TRACKER.md](../TRACKER.md).

# L03: The agent loop (ReAct)

**Level:** 2 The agent loop · **Time:** 1 h · **Lab:** [`labs/l03_agent_loop.py`](../labs/l03_agent_loop.py)

## Why it matters

This is the core of every agent. Once you have written one, frameworks stop being magic.

## Key ideas

- Loop: the model thinks, picks a tool or a final answer; the harness runs the tool and feeds back the observation.
- ReAct (reason + act) interleaves short reasoning with actions, so the model can react to what it observes.
- Stop conditions are not optional: a final action, a step limit, a token or cost budget, and a time limit.
- The trace (every call, tool and decision) is how you debug, evaluate and audit an agent.
- An agent is the right tool only when the steps can't be known in advance. Otherwise use a workflow (L05).

## Run the lab

```bash
python labs/l03_agent_loop.py                       # mock mode, no key
AGENTLAB_MODE=real python labs/l03_agent_loop.py   # your model (see README)
```

## Exercises

1. Read agentlab/agent.py end to end (about 60 lines). Draw the loop on paper.
2. Add a get_tax tool and a task that needs three tools.
3. Run in real mode with a small local model. How often does it break the JSON format?

## Read

- [ReAct paper (arXiv 2210.03629)](https://arxiv.org/abs/2210.03629)
- [Lilian Weng: LLM Powered Autonomous Agents](https://lilianweng.github.io/posts/2023-06-23-agent/)
- [mini-swe-agent (a whole agent in ~100 lines)](https://github.com/SWE-agent/mini-swe-agent)

## Check yourself

1. Name four stop conditions.
2. What does the observation message do?
3. Why keep a trace even when the answer is right?
4. When would you not use an agent?

When you can answer these without notes, tick L03 in [TRACKER.md](../TRACKER.md).

# L04: Designing tools

**Level:** 2 The agent loop · **Time:** 45 min · **Lab:** [`labs/l04_tool_design.py`](../labs/l04_tool_design.py)

## Why it matters

The model only knows your tools through their names, descriptions and errors. Tool design often matters more than prompt design.

## Key ideas

- One tool, one job; a name that says what it does; a description that says what it returns and the argument formats.
- Validate arguments in code and return errors the model can act on ('order_id must look like A-1234').
- Return small, relevant output: huge tool results flood the context (L09).
- Make risky tools explicit (delete, send, pay) so the harness can gate them (L11).
- Evaluate tools like code: run the agent on tasks and read the traces where it misused a tool.
- Agent-computer interface design (SWE-agent) showed that better tool interfaces raise success without changing the model.

## Run the lab

```bash
python labs/l04_tool_design.py                       # mock mode, no key
AGENTLAB_MODE=real python labs/l04_tool_design.py   # your model (see README)
```

## Exercises

1. Add a search_orders tool and make the agent find an order by customer name.
2. Return a 5,000-line result and watch the context grow; add truncation with a 'showing 20 of 5000' note.
3. Rewrite one tool description badly and measure the change in real mode.

## Read

- [Anthropic: Writing effective tools for agents](https://www.anthropic.com/engineering/writing-tools-for-agents)
- [SWE-agent: agent-computer interfaces (arXiv 2405.15793)](https://arxiv.org/abs/2405.15793)

## Check yourself

1. What makes a tool error useful?
2. Why keep tool output short?
3. Why mark tools as risky?
4. How do you test a tool description?

When you can answer these without notes, tick L04 in [TRACKER.md](../TRACKER.md).

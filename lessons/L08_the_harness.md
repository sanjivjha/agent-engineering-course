# L08: The harness

**Level:** 4 Harness engineering · **Time:** 1 h · **Lab:** [`labs/l08_harness.py`](../labs/l08_harness.py)

## Why it matters

Same model, different harness, very different agent. The 2025–26 shift: most agent quality and safety now comes from the harness, not the model.

## Key ideas

- Harness = everything around the model. Six parts (E T C S L V): Execution loop, Tool registry, Context manager, State store, Lifecycle hooks (policy, approvals), eValuation (traces, checks).
- Hooks let you add behaviour without touching the loop: before_llm (context), before_tool (permissions), after_tool (filtering), on_step (checkpoints).
- Coding-agent studies find harness choices (tools, context policy, test feedback) move results as much as switching models.
- Binding: one identity, one policy decision and one trace across all parts, so a run can be audited end to end.
- Research is now tuning harnesses automatically (Harness², CoEvoBench): treat the harness as code with tests.

## Run the lab

```bash
python labs/l08_harness.py                       # mock mode, no key
AGENTLAB_MODE=real python labs/l08_harness.py   # your model (see README)
```

## Exercises

1. Add a Budget (agentlab/guard.py) check in before_llm that stops the run.
2. Write the trace to JSONL and write a 10-line script that summarises it.
3. Swap sliding_window for fold() and compare token use.

## Read

- [Harness engineering for coding agents (arXiv 2609.00006)](https://arxiv.org/abs/2609.00006)
- [Harness²: recursive agent harnessing (arXiv 2610.14224)](https://arxiv.org/abs/2610.14224)
- [Meng et al., Agent Harness survey (preprint)](https://www.preprints.org/manuscript/202604.0428)

## Check yourself

1. Name the six harness parts.
2. Which hook would you use for an approval gate?
3. Why does the harness matter as much as the model?
4. What is 'binding'?

When you can answer these without notes, tick L08 in [TRACKER.md](../TRACKER.md).

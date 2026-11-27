# L06: Memory

**Level:** 3 Knowledge and memory · **Time:** 45 min · **Lab:** [`labs/l06_memory.py`](../labs/l06_memory.py)

## Why it matters

The context window forgets at the end of a session. Long-term memory makes agents personal and lets them learn (L16), and it is a new attack and privacy surface.

## Key ideas

- Short-term memory is the context window; long-term memory is an external store the agent reads and writes through tools.
- Kinds (CoALA): episodic (what happened), semantic (facts), procedural (how to do things, skills).
- Writing is a decision: what is worth saving, who may write, and how to correct a wrong memory.
- Reading is retrieval (L07): search by relevance, not 'load everything'.
- Memory needs deletion and expiry rules (privacy, and stale facts).
- Memory can be poisoned: an injected 'fact' persists across sessions (OWASP agentic risk).

## Run the lab

```bash
python labs/l06_memory.py                       # mock mode, no key
AGENTLAB_MODE=real python labs/l06_memory.py   # your model (see README)
```

## Exercises

1. Add a forget(fact) tool and a rule that a user can see and delete their memories.
2. Store a wrong fact and see it pollute later answers; add a 'source and date' field.
3. Give memories an expiry and filter them at read time.

## Read

- [CoALA: Cognitive Architectures for Language Agents (arXiv 2309.02427)](https://arxiv.org/abs/2309.02427)
- [MemGPT (arXiv 2310.08560)](https://arxiv.org/abs/2310.08560)

## Check yourself

1. Name the three kinds of long-term memory.
2. Why is memory a security risk?
3. Who should be able to delete a memory?
4. Why not just load all memories into the prompt?

When you can answer these without notes, tick L06 in [TRACKER.md](../TRACKER.md).

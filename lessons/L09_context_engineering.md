# L09: Context engineering

**Level:** 4 Harness engineering · **Time:** 1 h · **Lab:** [`labs/l09_context.py`](../labs/l09_context.py)

## Why it matters

Long agent runs fail when the context fills with noise, loses key facts, or gets too expensive. What the model sees each turn is a design decision.

## Key ideas

- Context is a budget: every token costs money and attention; models use the middle of long contexts poorly.
- Strategies: keep all, sliding window, compaction (summarise old turns), folding (replace finished sub-tasks with their results), sub-agents (L15), notes files.
- Prefix caches (provider prompt caching, engine prefix caching) only reuse an identical prefix. Compaction rewrites old text and breaks reuse; folding and append-only histories keep more of it.
- Layout: stable content first (system, tools, documents), changing content last. A timestamp at the top kills the cache.
- Pin what matters on purpose (task, a notes file, memory); a fact seen once in a tool result is easy to lose.
- Recent self-evolving agent work found folding beats rolling summaries for long tasks.

## Run the lab

```bash
python labs/l09_context.py                       # mock mode, no key
AGENTLAB_MODE=real python labs/l09_context.py   # your model (see README)
```

## Exercises

1. Change trigger and keep_last in compact() and plot tokens vs reuse.
2. Make fold() keep the key fact by putting it in the sub-task result.
3. Add a 'notes.md' tool the agent writes facts to, and pin it after the system prompt.

## Read

- [Anthropic: Effective context engineering for AI agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)
- [Autoresearch harness: context and skills in self-evolving agents (arXiv 2611.28244)](https://arxiv.org/abs/2611.28244)
- [Lost in the Middle (arXiv 2307.03172)](https://arxiv.org/abs/2307.03172)

## Check yourself

1. Why can compaction make a run more expensive?
2. What is the difference between compaction and folding?
3. Where should a timestamp go in a prompt?
4. How do you keep a key fact alive in a long run?

When you can answer these without notes, tick L09 in [TRACKER.md](../TRACKER.md).

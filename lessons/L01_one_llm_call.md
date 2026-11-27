# L01: One LLM call

**Level:** 1 Foundations · **Time:** 45 min · **Lab:** [`labs/l01_llm_call.py`](../labs/l01_llm_call.py)

## Why it matters

Every agent is a loop of LLM calls. Know exactly what one call is: what goes in, what comes out, and what it costs.

## Key ideas

- A call is a list of messages (system, user, assistant) in, and text out. The model has no memory between calls: you resend the history.
- Tokens, not words, are the unit of cost, context and speed. English is about 4 characters per token; other languages and code often cost more.
- Input and output tokens are priced differently (output often 3–5× more). Long histories make every turn more expensive.
- Temperature controls randomness. Agents usually want low temperature for tool calls.
- Prefill (reading the prompt) sets time to first token; decode (writing) sets time per output token.

## Run the lab

```bash
python labs/l01_llm_call.py                       # mock mode, no key
AGENTLAB_MODE=real python labs/l01_llm_call.py   # your model (see README)
```

## Exercises

1. Run in real mode with a local model (Ollama) and compare the token estimate with the server's reported usage.
2. Make a 10-turn conversation and plot prompt tokens per turn. What shape is it?
3. Change the prices to your provider's and estimate the monthly cost of 1,000 users × 20 turns.

## Read

- [Anthropic: Building effective agents (intro)](https://www.anthropic.com/engineering/building-effective-agents)
- [Transformer Explainer (interactive)](https://poloclub.github.io/transformer-explainer/)

## Check yourself

1. Why does a 10-turn chat cost more than 10 single questions?
2. What is the difference between prefill and decode?
3. Why can the same sentence cost more tokens in Hindi than in English?
4. What does temperature change?

When you can answer these without notes, tick L01 in [TRACKER.md](../TRACKER.md).

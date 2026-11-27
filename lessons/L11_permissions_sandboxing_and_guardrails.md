# L11: Permissions, sandboxing and guardrails

**Level:** 4 Harness engineering · **Time:** 1 h · **Lab:** [`labs/l11_guardrails.py`](../labs/l11_guardrails.py)

## Why it matters

Agents act. A document, web page or email can carry instructions (indirect prompt injection). You cannot rely on the model to resist; the harness must limit what it can do.

## Key ideas

- Four guardrail layers: input (filters, PII redaction, denied topics), output (schema, grounding, moderation), action (tool permissions, approvals, call caps), platform (rate and cost limits, kill switch).
- Least privilege: each agent gets only the tools and scopes its task needs, with short-lived credentials.
- Treat tool output as untrusted data: mark it, and never let it change permissions.
- Human approval for irreversible or high-impact actions; an autonomy ladder decides which actions need it.
- Sandbox code execution and file access (containers, no network by default).
- Pattern filters are easy to evade. The action layer is what you can rely on.

## Run the lab

```bash
python labs/l11_guardrails.py                       # mock mode, no key
AGENTLAB_MODE=real python labs/l11_guardrails.py   # your model (see README)
```

## Exercises

1. Rephrase the injected instruction so injection_score() misses it. Does the policy still hold?
2. Add a sandbox rule: read_doc may only read files inside data/docs.
3. Add an approve() function that asks you in the terminal (input()) before sending.

## Read

- [OWASP GenAI Security Project (LLM and agentic top risks)](https://genai.owasp.org/)
- [OpenAI: A practical guide to building agents (guardrails section)](https://cdn.openai.com/business-guides-and-resources/a-practical-guide-to-building-agents.pdf)

## Check yourself

1. Why is indirect injection hard to stop with filters?
2. Which layer stops a data leak even if the model is fooled?
3. What is least privilege for an agent?
4. Which actions should need a human?

When you can answer these without notes, tick L11 in [TRACKER.md](../TRACKER.md).

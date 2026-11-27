# L02: Structured output and tool calls

**Level:** 1 Foundations · **Time:** 45 min · **Lab:** [`labs/l02_structured_output.py`](../labs/l02_structured_output.py)

## Why it matters

A tool call is just structured output with a contract. Most agent failures in week one are format failures.

## Key ideas

- Ask for JSON with a clear schema; parse it defensively (models add prose, code fences, think tags).
- Validate types and required fields, then retry with the exact problem listed. 'Try again' alone often fails.
- Native function calling (provider APIs) and constrained decoding make format errors rarer, but you still validate.
- Valid JSON is not valid information: a well-formed answer can still be wrong.
- Cap retries (2–3). Endless retries are a cost bug.

## Run the lab

```bash
python labs/l02_structured_output.py                       # mock mode, no key
AGENTLAB_MODE=real python labs/l02_structured_output.py   # your model (see README)
```

## Exercises

1. Add a check that the date is a real calendar date.
2. Make the mock fail three times and see what the loop does; add a retry cap message.
3. In real mode, compare a plain prompt with your provider's JSON mode or tool-calling API.

## Read

- [Anthropic: Writing effective tools for agents](https://www.anthropic.com/engineering/writing-tools-for-agents)

## Check yourself

1. Why validate if the model 'always' returns JSON?
2. What should a retry message contain?
3. Give an example of valid JSON that is still wrong.
4. Why cap retries?

When you can answer these without notes, tick L02 in [TRACKER.md](../TRACKER.md).

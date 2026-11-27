# Agent Engineering: from basics to the newest ideas

[![labs](https://github.com/sanjivjha/agent-engineering-course/actions/workflows/labs.yml/badge.svg)](https://github.com/sanjivjha/agent-engineering-course/actions/workflows/labs.yml) ![python](https://img.shields.io/badge/python-3.10%2B-blue) ![deps](https://img.shields.io/badge/dependencies-none-brightgreen) ![license](https://img.shields.io/badge/license-MIT-lightgrey)

A hands-on course for engineers who want to understand AI agents properly. It starts with one LLM call and builds up to harnesses, context engineering, guardrails, evals and self-improving agents.

- **19 lessons in 6 levels.** Each has a short guide, a runnable lab, exercises, readings and self-check questions.
- **Its own small library, `agentlab/`.** About 700 lines of plain Python, with every part short enough to read in one sitting. No frameworks, no dependencies.
- **Runs offline by default.** Every lab has a deterministic mock model, so you can learn the mechanics with no API key. Switch to a real model with one environment variable.
- **One master tracker** (`TRACKER.md`) for your progress. Copy it, tick boxes, and check your percentage with `python tools/progress.py`.

## Quick start

```bash
git clone https://github.com/sanjivjha/agent-engineering-course.git
cd agent-engineering-course
python3 labs/l03_agent_loop.py            # Python 3.10+, nothing to install
python3 tools/run_all_labs.py             # runs every lab in mock mode
python3 tools/progress.py                 # your progress from TRACKER.md
```

### Use a real model (optional)

Any OpenAI-compatible server works: Ollama, vLLM, LM Studio or a cloud API.

```bash
# local, free: install Ollama, then
ollama pull qwen3:4b
AGENTLAB_MODE=real python3 labs/l03_agent_loop.py

# another server or model
export AGENTLAB_BASE_URL=http://localhost:8000/v1
export AGENTLAB_MODEL=your-model-name
export AGENTLAB_API_KEY=...        # only if your server needs one; never commit it
```

In real mode, the model's choices replace the scripted mock. Expect it to break the JSON format sometimes. That is part of the lesson.

## The levels

| Level | Lessons | You will be able to |
|---|---|---|
| 1. Foundations | L01 One LLM call · L02 Structured output | Explain what one call costs, and get reliable JSON |
| 2. The agent loop | L03 The loop (ReAct) · L04 Designing tools · L05 Workflows before agents | Write an agent from scratch and know when not to |
| 3. Knowledge and memory | L06 Memory · L07 Retrieval as a tool | Give an agent facts and long-term memory, and measure retrieval |
| 4. Harness engineering | L08 The harness · L09 Context engineering · L10 Checkpoints · L11 Guardrails · L12 MCP | Build the layer that makes agents reliable and safe |
| 5. Quality and operations | L13 Evals · L14 Observability and cost | Prove an agent works, and know its cost per successful task |
| 6. Advanced | L15 Multi-agent · L16 Self-improving agents · L17 Reasoning and verification | Use the newest patterns, and judge their claims |
| Capstone | L18 One agent, end to end, measured | Ship one small agent with real evals |
| Bridge (optional) | L19 From agentlab to frameworks | Rebuild the same agent in LangGraph, the OpenAI Agents SDK, smolagents and the Claude Agent SDK, and choose between them |

Full plan: [CURRICULUM.md](CURRICULUM.md). Progress: [TRACKER.md](TRACKER.md).

## How each lesson works

1. Read the guide in `lessons/` (10–15 minutes).
2. Run the lab in mock mode and read its code.
3. Do the exercises; run them in real mode where suggested.
4. Answer "Check yourself" without notes, then tick the lesson in `TRACKER.md`.

## Layout

```
agentlab/        the library: llm, tools, agent loop, trace, context, memory,
                 retrieval (BM25), checkpoint, guard, evals
lessons/         L01–L19 guides
labs/            l01–l18 runnable labs (mock by default); l19a–d optional framework labs
data/docs/       small sample documents (one contains a prompt injection on purpose)
tools/           progress.py, run_all_labs.py
TRACKER.md       master tracker: copy and tick
```

## Principles behind the course

- **Write the loop yourself once.** Then frameworks are a convenience, not magic. Lesson 19 maps every concept to four popular frameworks, so you can use what you learned at work.
- **Workflows before agents.** Add autonomy only when you can measure what it buys.
- **The harness matters as much as the model.** Tools, context, state, permissions and evals decide reliability.
- **Measure.** Cost per successful task, pass^k, and confidence intervals. One demo proves little.
- **Rely on checkable things.** Verifiers, tests and permissions beat reading the model's reasoning.

## Safety notes

- The labs never touch the network in mock mode. Lab 12 starts a local subprocess only.
- `data/docs/vendor_note.md` contains a fake prompt injection, used in L11.
- Never commit API keys. `.gitignore` excludes `.env` and lab outputs.

## License and credits

MIT (see [LICENSE](LICENSE)). Readings link to their original authors. The sample documents are made up.

Found a bug, or want to add a lab? Open an issue or a pull request. The labs must keep passing `python tools/run_all_labs.py`.

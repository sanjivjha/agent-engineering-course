# L19: From agentlab to frameworks

**Level:** 6 Advanced (optional) · **Time:** 1.5 h · **Labs:** `l19a_langgraph.py`, `l19b_openai_agents.py`, `l19c_smolagents.py`, `l19d_claude_agent_sdk.py`

## Why this course is plain Python, and why this lesson exists

The first 18 lessons use no framework on purpose:

- **You learn the mechanics, not an API.** In a framework, the loop, memory and tool calling sit behind a class. After writing them yourself (L03 is about 60 lines), nothing in a framework is magic any more.
- **The ideas outlast the frameworks.** Agent framework APIs change every few months. The loop, context management, checkpoints, guardrails and evals don't.
- **You can debug them.** When a framework agent misbehaves in production, the person who knows what is underneath is the one who fixes it.

At work you will probably use a framework. It gives you streaming, retries, tracing, persistence, integrations and team conventions. This lesson rebuilds the L03 pricing agent in four of them, so you can see the same parts under different names.

## The same ideas, four frameworks

| Our concept (lesson) | LangChain / LangGraph | OpenAI Agents SDK | smolagents | Claude Agent SDK |
|---|---|---|---|---|
| The loop (L03) | `create_agent(model, tools)`: a graph of model and tool nodes | `Runner.run_sync(agent, task)` | `ToolCallingAgent(...).run(task)` | `query(prompt, options)` |
| Tool (L04) | `@tool` (docstring = description) | `@function_tool` | `@tool` (docstring needs `Args:`) | `@tool(name, desc, schema)` in an MCP server |
| Step limit (L03) | `recursion_limit` in the run config | `max_turns` | `max_steps` | `max_turns` |
| Checkpoint / resume (L10) | `checkpointer` + `thread_id` | sessions | — | sessions: `resume`, `continue_conversation` |
| Hooks and guardrails (L08, L11) | `middleware` (human-in-the-loop, limits, summarisation) | `input_guardrails`, `output_guardrails` | — | `hooks` (`PreToolUse` deny/ask), `allowed_tools`, `permission_mode` |
| Context management (L09) | summarisation middleware | session memory | memory steps | built-in compaction, sub-agents |
| Sub-agents (L15) | sub-graphs, supervisor | `handoffs`, `agent.as_tool()` | `managed_agents` | `agents` (sub-agent definitions) |
| MCP (L12) | MCP adapters | `mcp_servers` | MCP tool collections | native (custom tools are MCP servers) |
| Trace and cost (L14) | LangSmith or OpenTelemetry | built-in tracing | logs, OpenTelemetry | `ResultMessage.total_cost_usd`, OpenTelemetry |
| Models | any (OpenAI-compatible, Anthropic, …) | any OpenAI-compatible | any | Claude only |

Framework details change; check each one's docs for the current names. The left-hand column won't change.

## When to use which

| If you need… | Consider | Why |
|---|---|---|
| To learn, or a small agent you fully control | **Plain Python** (this course) | Smallest code you own; easiest to debug |
| Complex, long-running workflows with explicit state, branches and human approval | **LangGraph** | Graph and state are explicit; strong checkpointing |
| A clean, minimal agent API with guardrails and hand-offs | **OpenAI Agents SDK** | Small surface, good defaults, works with other providers too |
| Lightweight agents, open models, or "code as action" | **smolagents** | Small and readable; CodeAgent cuts steps but needs a sandbox |
| A coding or file-system agent with a full harness built in | **Claude Agent SDK** | Claude Code's loop, tools, permissions, hooks and sub-agents as a library |

Before adding a framework, ask three questions. Does it make the code **simpler** for this task? Can you **see and test** what it does (traces, evals)? Can you **leave** it later without a rewrite?

## Run the labs

```bash
# without the frameworks installed, each lab prints how to install it and exits cleanly
python labs/l19a_langgraph.py

# with a framework installed, each lab builds the agent (no model call) to check your setup
pip install langchain langgraph langchain-openai openai-agents smolagents claude-agent-sdk
python labs/l19a_langgraph.py

# then run it for real against your model (Ollama or any OpenAI-compatible server)
AGENTLAB_MODE=real python labs/l19a_langgraph.py
```

The Claude Agent SDK lab needs Claude Code signed in, or an Anthropic API key, because it runs Claude models only.

## Exercises

1. Run the same task in all four frameworks in real mode. Compare steps, tokens and the shape of the trace with our L03 run.
2. Add L11's injected vendor note as a document tool in two frameworks. Which guardrail feature stops the email in each?
3. Port your L18 capstone to one framework. What became simpler? What became harder to see?

## Read

- [LangChain: agents (v1)](https://docs.langchain.com/oss/python/langchain/agents)
- [OpenAI Agents SDK](https://openai.github.io/openai-agents-python/)
- [smolagents](https://huggingface.co/docs/smolagents/index)
- [Claude Agent SDK](https://code.claude.com/docs/en/agent-sdk/overview)
- [Anthropic: Building effective agents (on frameworks)](https://www.anthropic.com/engineering/building-effective-agents)

## Check yourself

1. Name the framework feature that corresponds to our `Hooks.before_tool` in two frameworks.
2. Which frameworks give you checkpoints and resume out of the box?
3. What is the risk of a CodeAgent, and how do you contain it?
4. Give one reason to stay with plain Python and one reason to adopt a framework.

When you can answer these without notes, tick L19 in [TRACKER.md](../TRACKER.md).

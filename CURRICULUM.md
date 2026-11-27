# Curriculum

About 20 hours plus a capstone day. Do the levels in order; inside a level, lessons can be swapped.

## Suggested schedules

| Pace | Plan |
|---|---|
| **One week, full-time** | Day 1: L01–L05 · Day 2: L06–L09 · Day 3: L10–L14 · Day 4: L15–L17, L19 · Day 5: L18 capstone |
| **Four weeks, evenings** | Week 1: levels 1–2 · Week 2: levels 3–4 (L06–L09) · Week 3: L10–L14 · Week 4: level 6, L19 + capstone |

## Lessons

| # | Lesson | Level | Time | Key ideas | Lab |
|---|---|---|---|---|---|
| L01 | [One LLM call](lessons/L01_one_llm_call.md) | 1 | 45 min | messages, tokens, cost, prefill vs decode | l01 |
| L02 | [Structured output and tool calls](lessons/L02_structured_output_and_tool_calls.md) | 1 | 45 min | JSON contracts, validation, targeted retries | l02 |
| L03 | [The agent loop (ReAct)](lessons/L03_the_agent_loop_react.md) | 2 | 1 h | loop, observations, stop conditions, traces | l03 |
| L04 | [Designing tools](lessons/L04_designing_tools.md) | 2 | 45 min | descriptions, model-readable errors, small outputs | l04 |
| L05 | [Workflows before agents](lessons/L05_workflows_before_agents.md) | 2 | 45 min | chain, router, parallel, evaluator-optimizer | l05 |
| L06 | [Memory](lessons/L06_memory.md) | 3 | 45 min | episodic, semantic, procedural; deletion; poisoning | l06 |
| L07 | [Retrieval as a tool](lessons/L07_retrieval_as_a_tool_agentic_rag.md) | 3 | 1 h | BM25, citations, grounding, recall@k | l07 |
| L08 | [The harness](lessons/L08_the_harness.md) | 4 | 1 h | ETCSLV, hooks, binding | l08 |
| L09 | [Context engineering](lessons/L09_context_engineering.md) | 4 | 1 h | compaction vs folding, prefix caching, layout | l09 |
| L10 | [State, checkpoints and resume](lessons/L10_state_checkpoints_and_resume.md) | 4 | 45 min | atomic checkpoints, idempotency keys | l10 |
| L11 | [Permissions, sandboxing and guardrails](lessons/L11_permissions_sandboxing_and_guardrails.md) | 4 | 1 h | indirect injection, 4 layers, least privilege | l11 |
| L12 | [MCP and agent protocols](lessons/L12_mcp_and_agent_protocols.md) | 4 | 45 min | JSON-RPC tool servers, A2A, gateways | l12 |
| L13 | [Evaluating agents](lessons/L13_evaluating_agents.md) | 5 | 1 h | outcome vs trajectory, pass^k, CIs, judge kappa | l13 |
| L14 | [Observability and cost](lessons/L14_observability_and_cost.md) | 5 | 45 min | traces, cost per successful task, tool time | l14 |
| L15 | [Multi-agent systems and sub-agents](lessons/L15_multi-agent_systems_and_sub-agents.md) | 6 | 1 h | orchestrator-workers, isolated contexts, hand-offs | l15 |
| L16 | [Self-improving agents](lessons/L16_self-improving_agents.md) | 6 | 1 h | reflection, skill libraries, ablation, harness self-tuning | l16 |
| L17 | [Reasoning, verification and oversight](lessons/L17_reasoning_verification_and_oversight.md) | 6 | 1 h | CoT faithfulness, latent reasoning, generate-and-verify | l17 |
| L19 | [From agentlab to frameworks](lessons/L19_from_agentlab_to_frameworks.md) | 6 (optional) | 1.5 h | the same agent in LangGraph, OpenAI Agents SDK, smolagents, Claude Agent SDK; when to use which | l19a–d |
| L18 | [Capstone](lessons/L18_one_agent_end_to_end_measured.md) | — | 1 day | everything, measured | l18 |

## What is "new" in this course

Most agent tutorials stop at the loop and RAG. Levels 4–6 cover what changed in 2025–26:

- **Harness engineering** (L08): the layer around the model is now the main lever for quality and safety.
- **Context engineering** (L09): folding vs compaction, and why prompt-cache-friendly layout matters for cost.
- **Durable agents** (L10): checkpoints and idempotent side effects for long-running tasks.
- **Action-layer security** (L11): indirect prompt injection, and why permissions beat filters.
- **Honest evals** (L13): pass^k, confidence intervals, judge calibration.
- **Self-improving agents** (L16): lessons, skills, ablation-based curation, harness self-tuning.
- **Verification-first thinking** (L17): where AI progress is real (checkable tasks) and how to tell.
- **Framework bridge** (L19): the same agent in four frameworks, a concept-to-API map, and when a framework is worth it.

## Why plain Python first

Frameworks hide the loop, memory and tool calling behind classes, and their APIs change every few months. Writing each part once in plain Python teaches the ideas that last, and makes framework agents easy to debug later. L19 then maps every concept to LangChain/LangGraph, the OpenAI Agents SDK, smolagents and the Claude Agent SDK, because at work you will likely use one.

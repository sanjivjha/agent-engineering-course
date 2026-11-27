"""L19d: the L03 agent in the Claude Agent SDK (the Claude Code harness as a library).

This is the "full harness" end of the spectrum: the loop, context management, permissions,
hooks, sub-agents and built-in tools (files, bash, web) come with it. We add our own tools
through an in-process MCP server and a PreToolUse hook as a guardrail.

Our concept         -> Claude Agent SDK
Agent + loop        -> query(prompt, options) streams messages until a ResultMessage
Tool                -> @tool(name, description, schema) + create_sdk_mcp_server(...)  (L12: it IS MCP)
Policy (L11)        -> allowed_tools / disallowed_tools / permission_mode
Hooks (L08)         -> hooks={"PreToolUse": [HookMatcher(hooks=[fn])]}  (deny with a reason)
Budget (L14)        -> max_turns, max_budget_usd; ResultMessage.total_cost_usd

pip install claude-agent-sdk      (tested: 0.2). Needs Claude Code installed and signed in,
or an Anthropic API key in your environment. It runs Claude models only.
"""
import asyncio

from _framework import REAL, SYSTEM, TASK, built, calc, header, missing, price_of

header("L19d Claude Agent SDK")
try:
    from claude_agent_sdk import ClaudeAgentOptions, HookMatcher, ResultMessage, create_sdk_mcp_server, query, tool
except ImportError:
    missing("claude-agent-sdk")


@tool("get_price", "Unit price in USD of a product by name, e.g. 'widget'.", {"product": str})
async def get_price(args):
    return {"content": [{"type": "text", "text": price_of(args["product"])}]}


@tool("calculator", "Evaluate an arithmetic expression, e.g. '4.2*250'.", {"expression": str})
async def calculator(args):
    return {"content": [{"type": "text", "text": calc(args["expression"])}]}


async def no_shell(input_data, tool_use_id, context):
    """Guardrail: this agent only prices things, so any shell command is denied with a reason."""
    if input_data.get("tool_name") == "Bash":
        return {"hookSpecificOutput": {"hookEventName": "PreToolUse", "permissionDecision": "deny",
                                       "permissionDecisionReason": "Shell access is not allowed for the pricing agent."}}
    return {}


shop = create_sdk_mcp_server(name="shop", version="1.0.0", tools=[get_price, calculator])
options = ClaudeAgentOptions(
    system_prompt=SYSTEM,
    mcp_servers={"shop": shop},
    allowed_tools=["mcp__shop__get_price", "mcp__shop__calculator"],   # least privilege
    hooks={"PreToolUse": [HookMatcher(hooks=[no_shell])]},
    max_turns=6,
)


async def main():
    async for message in query(prompt=TASK, options=options):
        if isinstance(message, ResultMessage):
            print("Answer:", message.result)
            print(f"Turns: {message.num_turns}, cost: ${message.total_cost_usd or 0:.4f}")


if not REAL:
    built("Claude Agent SDK options: 2 MCP tools, an allow-list and a PreToolUse hook")
else:
    asyncio.run(main())

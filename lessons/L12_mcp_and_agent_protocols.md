# L12: MCP and agent protocols

**Level:** 4 Harness engineering · **Time:** 45 min · **Lab:** [`labs/l12_mcp_server.py`](../labs/l12_mcp_server.py)

## Why it matters

Protocols let agents use tools and other agents built by anyone. MCP became the standard way to plug tools into agents.

## Key ideas

- MCP (Model Context Protocol): a client in the agent talks JSON-RPC to tool servers; servers expose tools, resources and prompts.
- Transports: stdio for local servers, HTTP for remote ones; authentication matters for remote.
- A2A (agent-to-agent): agents publish 'agent cards' and exchange tasks and messages.
- A gateway in front of tools and agents centralises auth, rate and cost limits, and logging.
- Every MCP server is third-party code with your permissions: review it like a dependency.

## Run the lab

```bash
python labs/l12_mcp_server.py                       # mock mode, no key
AGENTLAB_MODE=real python labs/l12_mcp_server.py   # your model (see README)
```

## Exercises

1. Add a second tool to the toy server and call it from the client.
2. Wire the toy server into agentlab as a Tool whose fn makes the RPC call.
3. Install an official MCP SDK and rebuild the server properly.

## Read

- [Model Context Protocol docs](https://modelcontextprotocol.io)
- [A2A protocol](https://a2a-protocol.org)

## Check yourself

1. What problem does MCP solve?
2. MCP vs A2A in one sentence each?
3. Why put a gateway in front of tools?
4. Why review MCP servers like dependencies?

When you can answer these without notes, tick L12 in [TRACKER.md](../TRACKER.md).

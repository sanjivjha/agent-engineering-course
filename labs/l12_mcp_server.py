"""L12: a tiny MCP-style tool server. JSON-RPC 2.0 over stdin/stdout, like MCP's stdio transport.

The real Model Context Protocol has more (initialize handshake, capabilities, resources,
prompts, notifications) and official SDKs; use those in practice. This lab shows the core:
a client starts a server process, lists its tools, and calls one. Any agent can now use
tools written by someone else, in another language, without code changes.

Run:  python labs/l12_mcp_server.py           (client: starts the server below as a subprocess)
"""
import json
import subprocess
import sys

TOOLS = [{"name": "word_count", "description": "Count words in a text.",
          "inputSchema": {"type": "object", "properties": {"text": {"type": "string"}}, "required": ["text"]}}]


def serve() -> None:
    for line in sys.stdin:
        req = json.loads(line)
        if req["method"] == "tools/list":
            result = {"tools": TOOLS}
        elif req["method"] == "tools/call" and req["params"]["name"] == "word_count":
            n = len(req["params"]["arguments"]["text"].split())
            result = {"content": [{"type": "text", "text": str(n)}]}
        else:
            print(json.dumps({"jsonrpc": "2.0", "id": req["id"], "error": {"code": -32601, "message": "not found"}}), flush=True)
            continue
        print(json.dumps({"jsonrpc": "2.0", "id": req["id"], "result": result}), flush=True)


def client() -> None:
    from _common import header
    header("L12 MCP-style tool server")
    proc = subprocess.Popen([sys.executable, __file__, "--serve"], stdin=subprocess.PIPE, stdout=subprocess.PIPE, text=True)

    def rpc(i, method, params=None):
        proc.stdin.write(json.dumps({"jsonrpc": "2.0", "id": i, "method": method, "params": params or {}}) + "\n")
        proc.stdin.flush()
        return json.loads(proc.stdout.readline())

    tools = rpc(1, "tools/list")["result"]["tools"]
    print("Server offers:", [(t["name"], t["description"]) for t in tools])
    out = rpc(2, "tools/call", {"name": "word_count", "arguments": {"text": "agents use tools through a protocol"}})
    print("tools/call ->", out["result"]["content"][0]["text"])
    print("unknown    ->", rpc(3, "tools/call", {"name": "rm_rf", "arguments": {}})["error"]["message"])
    proc.stdin.close()
    proc.wait()
    print("\nMCP = agent-to-tool. A2A = agent-to-agent (tasks, messages, agent cards).")
    print("A gateway in front of both handles auth, rate and cost limits, and logging.")


if __name__ == "__main__":
    serve() if "--serve" in sys.argv else client()

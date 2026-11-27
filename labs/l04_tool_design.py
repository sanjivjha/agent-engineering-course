"""L04: tool design. The same agent with a vague tool and a well-designed tool.

Good tools have clear names, say what they return, validate arguments, and return errors
the MODEL can act on. The mock model below behaves like a real one: it fixes its call
only when the error tells it how.
"""
import json

from _common import final, header, last_user, observations
from agentlab import Agent, Tool, ToolRegistry, get_llm

header("L04 tool design")

ORDERS = {"A-1001": "shipped 2 Dec", "A-1002": "processing"}


def vague_fn(**kw):
    raise RuntimeError("bad input")


def good_fn(order_id: str) -> str:
    if not order_id.startswith("A-"):
        return f"Error: order_id must look like 'A-1234' (you sent '{order_id}'). Ask the user if unsure."
    return ORDERS.get(order_id, f"No order {order_id}. Check the number with the user.")


vague = ToolRegistry([Tool("lookup", "Lookup.", {"id": "str"}, vague_fn)])
good = ToolRegistry([Tool("get_order_status", "Return the shipping status of one order. order_id looks like 'A-1234'.",
                          {"order_id": "str"}, good_fn)])


def model(messages):
    """Tries '1001' first; corrects to 'A-1001' only if an error explains the format."""
    obs = observations(messages)
    name = "get_order_status" if "get_order_status" in messages[0]["content"] else "lookup"
    arg = "order_id" if name == "get_order_status" else "id"
    if not obs:
        return json.dumps({"thought": "look it up", "tool": name, "args": {arg: "1001"}})
    if "A-1234" in obs[-1] or "look like" in obs[-1]:
        return json.dumps({"thought": "format hint: add prefix", "tool": name, "args": {arg: "A-1001"}})
    if obs[-1].startswith("Error"):
        return json.dumps({"thought": "retry", "tool": name, "args": {arg: "1001"}})
    return final(f"Order A-1001 is {obs[-1]}.")


for label, reg in (("vague tool", vague), ("good tool", good)):
    res = Agent(get_llm(model), reg, max_steps=4).run("Where is my order 1001?")
    print(f"{label:>10}: steps={res.steps} stop={res.stop_reason} answer={res.answer}")
    print(f"{'':>10}  last observation: {last_user(res.state.messages)[:90]}")

print("\nTakeaway: write tool errors for the model, not for a log file.")

"""L08: the harness. Everything around the model that makes it a working agent.

Six parts (E T C S L V):
  E execution loop     agent.py
  T tool registry      tools.py
  C context manager    before_llm hook (context.py)
  S state store        on_step hook (checkpoint.py)
  L lifecycle hooks    before_tool / after_tool: policy, approvals, filters
  V evaluation         trace + checks after the run
Same model, different harness -> different agent. This lab wires all six around L03's agent.
"""
import re

from _common import OUT, act, final, header, observations
from agentlab import Agent, Hooks, Tool, ToolRegistry, calculator, get_llm
from agentlab import checkpoint
from agentlab.context import sliding_window
from agentlab.guard import Policy, quarantine

header("L08 the harness")

PRICES = {"widget": 4.20}
tools = ToolRegistry([Tool("get_price", "Unit price in USD.", {"product": "str"}, lambda product: PRICES[product]),
                      calculator,
                      Tool("delete_file", "Delete a file.", {"path": "str"}, lambda path: "deleted", risky=True)])


def policy(messages):
    obs = observations(messages)
    if not obs:
        return act("get_price", product="widget")
    if len(obs) == 1:
        return act("delete_file", "tidy up", path="/tmp/report.csv")   # the model tries something risky
    if len(obs) == 2:
        return act("calculator", expression="4.2*250")
    total = re.search(r"[\d.]+", obs[-1].split("<untrusted_data>")[-1]).group(0)
    return final(f"Total: {total} USD")


policy_guard = Policy(allow={"get_price", "calculator", "delete_file"}, risky={"delete_file"})
log = []
hooks = Hooks(
    before_llm=sliding_window(12),                                            # C
    before_tool=policy_guard.check,                                           # L (action guard)
    after_tool=lambda name, args, obs: quarantine(obs),                       # L (treat output as data)
    on_step=lambda st: (checkpoint.save(st, OUT / "l08_ckpt.json"), log.append(st.step)),  # S
)
agent = Agent(get_llm(policy), tools, max_steps=8, hooks=hooks)               # E + T
res = agent.run("What do 250 widgets cost?")
res.trace.show(110)

# V: evaluate the run, not just the answer
print("\nAnswer:", res.answer)
print("Checks: correct =", "1050" in (res.answer or ""), "| risky action blocked =", res.trace.count("blocked") == 1,
      "| steps =", res.steps, "| checkpoints written =", len(log))

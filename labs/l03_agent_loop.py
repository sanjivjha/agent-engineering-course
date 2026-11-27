"""L03: the agent loop. Think, act, observe, repeat. Then see why stop conditions matter.

Read agentlab/agent.py first: the whole loop is about 60 lines.
"""
from _common import act, final, header, observations
from agentlab import Agent, Tool, ToolRegistry, calculator, get_llm

header("L03 the agent loop")

PRICES = {"widget": 4.20, "gadget": 12.50, "doohickey": 0.99}
price = Tool("get_price", "Unit price in USD of a product by name.", {"product": "str"},
             lambda product: PRICES.get(product.lower(), f"unknown product '{product}'"))
tools = ToolRegistry([price, calculator])


def policy(messages):
    obs = observations(messages)
    if len(obs) == 0:
        return act("get_price", "I need the widget price first.", product="widget")
    if len(obs) == 1:
        return act("calculator", "Multiply by quantity.", expression=f"{obs[0]}*250")
    return final(f"250 widgets cost {obs[1]} USD.", "I have the total.")


agent = Agent(get_llm(policy), tools, max_steps=6)
res = agent.run("How much do 250 widgets cost?")
res.trace.show()
print(f"\nAnswer: {res.answer}\nSteps: {res.steps}, stop: {res.stop_reason}, usage: {agent.llm.usage()}")

# A model that never finishes. Without max_steps this loop would run (and bill) forever.
looping = Agent(get_llm(lambda m: act("get_price", "check again", product="widget")), tools, max_steps=4)
res2 = looping.run("How much is a widget?")
print(f"\nLooping model -> stop: {res2.stop_reason} after {res2.steps} steps, answer: {res2.answer}")
print("Every loop needs: a step limit, a token/cost budget, and a clear 'final' action.")

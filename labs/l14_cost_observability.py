"""L14: observability and cost. Where does an agent's time and money go?

Tools have simulated latencies. We trace every event, then compute:
  share of time in the model vs in tools
  cost per attempt and cost per SUCCESSFUL task (cost per attempt / success rate)
"""
import random
import time

from _common import OUT, act, final, header, observations
from agentlab import Agent, Tool, ToolRegistry, get_llm

header("L14 observability and cost")
rng = random.Random(3)
timing = {"model": 0.0, "tools": 0.0}


def slow_tool(name, seconds):
    def fn(**kw):
        time.sleep(seconds)
        return f"{name} ok"
    return fn


tools = ToolRegistry([Tool("run_tests", "Run the test suite.", {}, slow_tool("tests", 0.06)),
                      Tool("build", "Build the project.", {}, slow_tool("build", 0.04)),
                      Tool("read_file", "Read a file.", {"path": "str"}, slow_tool("read", 0.005))])


def coder(messages):
    time.sleep(0.02)  # model latency
    obs = observations(messages)
    plan = [act("read_file", path="app.py"), act("build"), act("run_tests")]
    if len(obs) < 3:
        return plan[len(obs)]
    return final("fixed" if rng.random() < 0.6 else "gave up")


results, total_cost = [], 0.0
for i in range(10):
    agent = Agent(get_llm(coder), tools)
    t0 = time.time()
    res = agent.run("Fix the failing test.")
    wall = time.time() - t0
    tool_time = sum(0.06 if c["tool"] == "run_tests" else 0.04 if c["tool"] == "build" else 0.005
                    for c in res.state.tool_calls)
    timing["tools"] += tool_time
    timing["model"] += wall - tool_time
    total_cost += agent.llm.cost(usd_per_m_in=3, usd_per_m_out=15)
    results.append(res.answer == "fixed")
    if i == 0:
        res.trace.save(OUT / "l14_trace.jsonl")

share = timing["tools"] / (timing["tools"] + timing["model"])
success = sum(results) / len(results)
print(f"time in tools: {share:.0%} of agent time (model {1 - share:.0%})")
print(f"success rate: {success:.0%}")
print(f"cost per attempt: ${total_cost / 10:.5f}   cost per successful task: ${total_cost / 10 / max(success, 1e-9):.5f}")
print("Trace of run 1 saved to labs/_out/l14_trace.jsonl")
print("\nIf tools dominate, a faster model will not help much; cache builds, run fewer tests, parallelise tools.")

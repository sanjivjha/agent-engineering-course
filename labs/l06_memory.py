"""L06: memory. The context window is short-term memory; a store is long-term memory.

Session 1: the user states a preference; the agent saves it.
Session 2: a NEW agent (empty context) searches memory and uses it.
"""
from _common import OUT, act, final, header, observations, task_of
from agentlab import Agent, Tool, ToolRegistry, get_llm
from agentlab.memory import Memory

header("L06 memory")

path = OUT / "l06_memory.jsonl"
path.unlink(missing_ok=True)
mem = Memory(path)
tools = ToolRegistry([
    Tool("remember", "Save a durable fact about the user for future sessions.", {"fact": "str"},
         lambda fact: (mem.add(fact, kind="semantic"), "saved")[1]),
    Tool("recall", "Search saved facts about the user.", {"query": "str"},
         lambda query: [m["text"] for m in mem.search(query)] or "nothing found"),
])


def policy(messages):
    task, obs = task_of(messages), observations(messages)
    if "vegetarian" in task and not obs:
        return act("remember", "durable preference", fact="User is vegetarian and lives in Pune.")
    if "vegetarian" in task:
        return final("Noted: I'll remember you're vegetarian.")
    if not obs:
        return act("recall", "check preferences first", query="user food preference vegetarian")
    pref = obs[0]
    return final(f"Based on what I know ({pref}), try a paneer tikka place near you.")


Agent(get_llm(policy), tools).run("Please remember I'm vegetarian. I live in Pune.")
print("Memory file now holds:", [m["text"] for m in Memory(path).items])

fresh = Agent(get_llm(policy), tools)  # new session: nothing in its context window
res = fresh.run("Suggest a dinner place for me.")
print("Session 2 answer:", res.answer)
print("\nKinds of memory: episodic (what happened), semantic (facts), procedural (how-to / skills).")
print("Questions to always ask: who may write it, how is it searched, when is it deleted?")

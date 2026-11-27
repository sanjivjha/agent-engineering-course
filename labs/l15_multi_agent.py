"""L15: orchestrator and sub-agents. Each sub-agent gets a FRESH, small context and returns
only its result. Compare the orchestrator's context size with one agent doing everything.
"""
from _common import DOCS, act, final, header, observations, task_of
from agentlab import Agent, Tool, ToolRegistry, get_llm, messages_tokens
from agentlab.retrieval import BM25, load_chunks

header("L15 multi-agent: orchestrator and sub-agents")

chunks = [c for c in load_chunks(DOCS) if not c[0].startswith("vendor")]
index = BM25([t for _, t in chunks])
search = Tool("search_docs", "Search policies.", {"query": "str"},
              lambda query: "\n".join(chunks[i][1] + (" filler " * 150) for i, _ in index.search(query, 1)))


def researcher(messages):
    obs = observations(messages)
    q = task_of(messages)
    if not obs:
        return act("search_docs", query=q)
    words = q.lower().split()
    lines = [ln for ln in obs[0].splitlines() if ln.strip() and not ln.startswith("#")]
    best = max(lines, key=lambda ln: sum(w in ln.lower() for w in words))
    return final(best.replace(" filler", "").strip()[:160])


def run_subagent(question: str) -> str:
    sub = Agent(get_llm(researcher), ToolRegistry([search]), max_steps=3)
    return sub.run(question).answer or "no answer"


QUESTIONS = ["parental leave weeks", "hotel limit London", "password length characters"]


def orchestrator(messages):
    obs = observations(messages)
    if len(obs) < len(QUESTIONS):
        return act("ask_researcher", question=QUESTIONS[len(obs)])
    return final("Summary for new joiner:\n- " + "\n- ".join(obs))


orch = Agent(get_llm(orchestrator), ToolRegistry([Tool("ask_researcher", "Delegate one question.", {"question": "str"},
                                                       run_subagent)]), max_steps=6)
res = orch.run("Write a 3-point policy summary for a new joiner.")
print(res.answer)
print(f"\nOrchestrator final context: ~{messages_tokens(res.state.messages)} tokens")


def solo(messages):
    obs = observations(messages)
    if len(obs) < len(QUESTIONS):
        return act("search_docs", query=QUESTIONS[len(obs)])
    return final("(same summary)")


solo_res = Agent(get_llm(solo), ToolRegistry([search]), max_steps=6).run("Write a 3-point policy summary.")
print(f"Single agent final context: ~{messages_tokens(solo_res.state.messages)} tokens (all raw search results)")
print("\nSub-agents isolate context. The cost: more calls, and errors can compound across hand-offs.")

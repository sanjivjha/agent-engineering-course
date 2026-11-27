"""L18 capstone template: one agent, end to end, measured.

Fill in the TODOs. Keep each part small. The checklist in lessons/L18_capstone.md says what
"done" means. Run in mock mode while building, then AGENTLAB_MODE=real for the final numbers.
"""
from _common import DOCS, OUT, act, final, header, observations
from agentlab import Agent, Hooks, Tool, ToolRegistry, get_llm
from agentlab.context import sliding_window
from agentlab.evals import EvalTask, run_suite, wilson_interval
from agentlab.guard import Budget, Policy, quarantine
from agentlab.retrieval import BM25, load_chunks

header("L18 capstone")

# 1. TOOLS: what can your agent do? (least privilege: only what the task needs)
chunks = load_chunks(DOCS)
index = BM25([t for _, t in chunks])
tools = ToolRegistry([
    Tool("search_docs", "Search company documents; returns [source] snippets.", {"query": "str"},
         lambda query: "\n".join(f"[{chunks[i][0]}] {chunks[i][1][:300]}" for i, _ in index.search(query, 2))),
    # TODO: add one more tool your use case needs
])

# 2. HARNESS: context, guardrails, budget
policy = Policy(allow=set(tools.tools))
hooks = Hooks(before_llm=sliding_window(10), before_tool=policy.check,
              after_tool=lambda n, a, o: quarantine(o))
budget = Budget(max_llm_calls=8)


# 3. MOCK MODEL for offline development (replace behaviour by running in real mode)
def mock(messages):
    obs = observations(messages)
    if not obs:
        return act("search_docs", query=messages[1]["content"])
    return final("See " + obs[0].split("]")[0].split("[")[-1])


def make_agent():
    return Agent(get_llm(mock), tools, max_steps=6, hooks=hooks)


# 4. EVALS: at least 20 tasks in your real capstone. Three here to start.
tasks = [
    EvalTask("leave", "How many paid leave days per year?", check=lambda a: a is not None and "leave" in a),
    EvalTask("hotel", "Hotel limit in Tokyo?", check=lambda a: a is not None and "travel" in a),
    EvalTask("mfa", "Is MFA required for VPN?", check=lambda a: a is not None and "security" in a),
]
rep = run_suite(make_agent, tasks, k=1)
lo, hi = wilson_interval(round(rep["pass_rate"] * len(tasks)), len(tasks))
print(f"pass rate {rep['pass_rate']:.0%} (95% CI {lo:.0%}–{hi:.0%}); trajectory ok {rep['trajectory_ok']:.0%}")
# TODO: cost per successful task (see L14), one injection test (see L11), write-up in your README

"""L09: context engineering. Four strategies on the same 24-step task.

Measures for each strategy:
  tokens sent    total prompt tokens over the run (cost and latency)
  prefix reuse   how much of each prompt repeats the previous one exactly (cache hits)
  fact kept      is the key fact from step 1 still visible at the end?
Compaction saves tokens but rewrites old text, so cache reuse falls. Folding replaces only
finished sub-tasks with their results, which keeps more of the prefix stable.
"""
from _common import header
from agentlab.context import compact, fold, keep_all, prefix_reuse, sliding_window
from agentlab.llm import messages_tokens

header("L09 context engineering")

SYSTEM = {"role": "system", "content": "You are a data agent. " + "Tool manual line. " * 60}
TASK = {"role": "user", "content": "Audit 6 tables."}


def history(steps: int):
    msgs = []
    for i in range(steps):
        msgs.append({"role": "assistant", "content": f'{{"tool": "inspect", "args": {{"table": "t{i // 4}", "step": {i}}}}}'})
        done = (i % 4 == 3)
        body = f"rows=1000 nulls=3 schema ok " + "detail " * 40
        if i == 0:
            body = "KEY FACT: the fiscal year starts in April. " + body
        msgs.append({"role": "user", "content": f"Observation: {body}" + (f" SUBTASK DONE: table t{i // 4} clean" if done else "")})
    return msgs


strategies = {"keep_all": keep_all, "sliding_window(6)": sliding_window(6),
              "compact": compact(None, keep_last=4, trigger=8), "fold": fold()}
print(f"{'strategy':<18} {'tokens sent':>12} {'prefix reuse':>13} {'fact kept':>10}")
for name, strat in strategies.items():
    total, reuse, prev = 0, [], None
    for step in range(1, 25):
        prompt = strat([SYSTEM, TASK] + history(step))
        total += messages_tokens(prompt)
        if prev is not None:
            reuse.append(prefix_reuse(prev, prompt))
        prev = prompt
    kept = any("fiscal year starts in April" in m["content"] for m in prompt)
    print(f"{name:<18} {total:>12,} {sum(reuse) / len(reuse):>12.0%} {str(kept):>10}")

print("\nRules of thumb: stable content first (system, tools, docs), changing content last;")
print("never put a timestamp at the top; summarise or fold only finished work.")
print("A fact seen once in a tool result is easy to lose: pin it (task, notes file or memory) on purpose.")

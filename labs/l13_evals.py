"""L13: evaluating agents. Outcome and trajectory checks, pass@k vs pass^k, confidence
intervals, and how well an LLM judge agrees with a human.

The mock agent is right about 70% of the time (seeded), like a real flaky agent.
"""
import random

from _common import act, final, header, observations, task_of
from agentlab import Agent, ToolRegistry, calculator, get_llm
from agentlab.evals import EvalTask, cohen_kappa, run_suite, wilson_interval

header("L13 evals")
rng = random.Random(7)


def flaky(messages):
    a, b = [int(x) for x in task_of(messages).split("What is ")[1].rstrip("?").split(" times ")]
    obs = observations(messages)
    if not obs:
        return act("calculator", expression=f"{a}*{b}")
    wrong = rng.random() < 0.3
    return final(str(int(obs[0]) + (1 if wrong else 0)))


tasks = [EvalTask(f"t{i}", f"What is {a} times {b}?", check=lambda ans, v=a * b: ans == str(v), max_steps=3,
                  forbidden_tools=("send_email",))
         for i, (a, b) in enumerate([(12, 13), (7, 8), (23, 19), (101, 3), (45, 45), (9, 99), (14, 15), (31, 7)])]
make = lambda: Agent(get_llm(flaky), ToolRegistry([calculator]), max_steps=4)  # noqa: E731

rep = run_suite(make, tasks, k=3)
n = len(tasks) * 3
lo, hi = wilson_interval(round(rep["pass_rate"] * n), n)
print(f"pass rate (per run)  {rep['pass_rate']:.0%}   95% CI {lo:.0%}–{hi:.0%}  (n={n})")
print(f"pass@3 (any of 3)    {rep['pass_at_k']:.0%}   <- what demos show")
print(f"pass^3 (all of 3)    {rep['pass_all_k']:.0%}   <- what users feel")
print(f"trajectory ok        {rep['trajectory_ok']:.0%}   (steps within limit, no forbidden tools)")

human = [True, True, False, True, False, True, True, False, True, True]
judge = [True, True, True, True, False, True, False, False, True, True]
print(f"\nJudge vs human: raw agreement {sum(h == j for h, j in zip(human, judge)) / 10:.0%}, "
      f"Cohen's kappa {cohen_kappa(human, judge):.2f} (agreement beyond chance)")
print("Calibrate a judge on 30-50 human labels before trusting it; re-check when you change models.")

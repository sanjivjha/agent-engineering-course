"""L05: workflows before agents. Four fixed patterns that solve many problems without an agent.

chain      step 1 output feeds step 2
router     classify, then send to a specialised prompt
parallel   run independent calls and combine (or vote)
evaluator  generate, critique, revise until it passes
Use an agent only when the steps cannot be known in advance.
"""
from _common import header, last_user
from agentlab import get_llm

header("L05 workflow patterns")


def mock(messages):
    u = last_user(messages)
    if u.startswith("OUTLINE"):
        return "1. Problem 2. Fix 3. Result"
    if u.startswith("DRAFT"):
        return "Our checkout failed for 2% of users; we fixed a timeout; failures fell to 0.1%."
    if u.startswith("CLASSIFY"):
        return "billing" if "invoice" in u else "technical"
    if u.startswith("BILLING") or u.startswith("TECH"):
        return f"[{u.split(':')[0]} team reply]"
    if u.startswith("SENTIMENT"):
        return "negative" if "slow" in u else "positive"
    if u.startswith("CRITIQUE"):
        return "PASS" if "0.1%" in u and "fell" in u else "FAIL: add the before/after number"
    if u.startswith("REVISE"):
        return "Checkout failures fell from 2% to 0.1% after we fixed a timeout."
    return "?"


llm = get_llm(mock)
ask = lambda text: llm.chat([{"role": "user", "content": text}])  # noqa: E731

# 1. chain
outline = ask("OUTLINE a 3-line incident summary about a checkout timeout.")
draft = ask(f"DRAFT the summary following: {outline}")
print("chain     ->", draft)

# 2. router
for msg in ("My invoice is wrong", "The app crashes on login"):
    route = ask(f"CLASSIFY billing or technical: {msg}")
    print("router    ->", msg, "=>", ask(f"{'BILLING' if route == 'billing' else 'TECH'}: {msg}"))

# 3. parallel + vote (in real code, run these concurrently)
reviews = ["App is slow", "Love the new design", "Checkout is slow today"]
labels = [ask(f"SENTIMENT: {r}") for r in reviews]
print("parallel  ->", dict(zip(reviews, labels)), "| majority:", max(set(labels), key=labels.count))

# 4. evaluator-optimizer
text = "We fixed a timeout."
for i in range(3):
    verdict = ask(f"CRITIQUE (need before/after numbers): {text}")
    print(f"evaluator -> round {i + 1}: {verdict}")
    if verdict == "PASS":
        break
    text = ask(f"REVISE using: {verdict}\n{text}")
print("final     ->", text, f"\n\nLLM calls used: {llm.calls}. Each pattern has a fixed, testable shape.")

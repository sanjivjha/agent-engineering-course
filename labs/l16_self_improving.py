"""L16: self-improving agents (the safe kind: memory and skills, not weights).

Round 1: the agent fails date questions because the tool wants ISO dates; after each
failure it writes a LESSON (procedural memory). Round 2: it retrieves the lesson first and
succeeds. Then an ABLATION removes each skill in turn and deletes the ones with no effect.
Recent research finds that deleting unused skills matters as much as adding new ones.
"""
import datetime as dt

from _common import OUT, act, final, header, observations, task_of
from agentlab import Agent, Tool, ToolRegistry, get_llm
from agentlab.memory import Memory

header("L16 self-improving agent")
path = OUT / "l16_skills.jsonl"
path.unlink(missing_ok=True)
mem = Memory(path)
mem.add("For any date question, always add 1 day to be safe.", kind="procedural", name="bad_skill")


def weekday(date: str) -> str:
    return dt.date.fromisoformat(date).strftime("%A")  # raises on '3 March 2027'


tools = ToolRegistry([Tool("weekday", "Day of week for a date.", {"date": "str"}, weekday)])
MONTHS = {m: i for i, m in enumerate(["January", "February", "March", "April", "May", "June", "July", "August",
                                      "September", "October", "November", "December"], 1)}


def model(messages):
    task, obs = task_of(messages), observations(messages)
    d, mon, y = task.split("on ")[1].rstrip("?").split()
    knows_iso = "LESSON" in messages[0]["content"] and "ISO" in messages[0]["content"]
    arg = f"{y}-{MONTHS[mon]:02d}-{int(d):02d}" if knows_iso else f"{d} {mon} {y}"
    if not obs:
        return act("weekday", date=arg)
    return final(obs[0] if not obs[0].startswith("Error") else "FAILED: " + obs[0][:60])


def run_round(label, dates, skip=None, quiet=False):
    wins = 0
    for d in dates:
        lessons = [m for m in mem.search("date weekday tool format", k=3, kind="procedural") if m.get("name") != skip]
        extra = "\n".join("LESSON: " + m["text"] for m in lessons)
        res = Agent(get_llm(model), tools, extra_system=extra).run(f"What weekday is it on {d}?")
        ok = res.answer is not None and not res.answer.startswith("FAILED")
        wins += ok
        for m in lessons:
            mem.record_use(m, ok)
        if not ok and not any("ISO" in m["text"] for m in mem.items):
            mem.add("The weekday tool needs ISO dates (YYYY-MM-DD); convert month names first.",
                    kind="procedural", name="iso_dates")
    if not quiet:
        print(f"{label}: {wins}/{len(dates)} correct")
    return wins


dates = ["3 March 2027", "14 July 2026", "1 January 2028", "25 December 2026"]
run_round("Round 1 (no lessons yet)", dates)
run_round("Round 2 (lessons retrieved)", dates)
run_round("Round 3", dates)
# Ablation: does each skill change results? A skill with no effect costs tokens and adds risk.
base = run_round("all skills", dates, quiet=True)
for m in list(mem.items):
    without = run_round("", dates, skip=m["name"], quiet=True)
    verdict = "keep (helps)" if without < base else "delete (no measurable effect)"
    print(f"ablation: without '{m['name']}' -> {without}/{len(dates)} vs {base}/{len(dates)} -> {verdict}")
    if without >= base:
        mem.items.remove(m)
print("Skills kept:", [m.get("name") for m in mem.items])
print("\nSelf-improvement here changed memory, not weights: easy to inspect, test and roll back.")

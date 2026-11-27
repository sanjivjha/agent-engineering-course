"""L02: structured output. Ask for JSON, validate it, and retry with the error message.

Tool calling is structured output with a contract. Validation + a readable error + one retry
fixes most format failures. Valid JSON is still not proof that the content is right.
"""
import json

from _common import header
from agentlab import Scripted, get_llm, parse_action
from agentlab.guard import check_schema

header("L02 structured output")

SCHEMA = {"name": str, "date": str, "attendees": int}
PROMPT = ("Extract the meeting as JSON with keys name (string), date (YYYY-MM-DD), attendees (integer).\n"
          "Text: 'Budget review with 12 people on 3 March 2027.'")

# Mock: first reply is sloppy (attendees as text, extra prose), second is correct.
llm = get_llm(Scripted([
    'Sure! Here it is: {"name": "Budget review", "date": "3 March 2027", "attendees": "twelve"}',
    '{"name": "Budget review", "date": "2027-03-03", "attendees": 12}',
]))

messages = [{"role": "user", "content": PROMPT}]
for attempt in range(1, 4):
    reply = llm.chat(messages)
    obj = parse_action(reply)
    problems = ["not JSON"] if "error" in obj else check_schema(obj, SCHEMA)
    if not problems and not obj["date"][:4].isdigit():
        problems.append("date must be YYYY-MM-DD")
    print(f"Attempt {attempt}: {reply}\n  problems: {problems or 'none'}")
    if not problems:
        print("\nValid:", json.dumps(obj))
        break
    messages += [{"role": "assistant", "content": reply},
                 {"role": "user", "content": f"Fix these problems and reply with JSON only: {problems}"}]

print("\nTakeaway: the retry message names the exact problem. 'Try again' alone often fails.")

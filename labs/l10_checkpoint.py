"""L10: state, checkpoints and resume. The process crashes at step 3; we resume, and the
side-effect ledger makes sure the email is not sent twice.
"""
from _common import OUT, act, final, header, observations
from agentlab import Agent, Hooks, Tool, ToolRegistry, get_llm
from agentlab import checkpoint
from agentlab.checkpoint import SideEffectLedger, idempotency_key

header("L10 checkpoints and resume")

CK, LEDGER = OUT / "l10_ckpt.json", OUT / "l10_ledger.txt"
CK.unlink(missing_ok=True)
LEDGER.unlink(missing_ok=True)
sent = []
ledger = SideEffectLedger(LEDGER)


def send_email(to: str, body: str) -> str:
    key = idempotency_key("send_email", {"to": to, "body": body})
    if ledger.seen(key):
        return "already sent (idempotency key matched); not sending again"
    sent.append(to)
    ledger.mark(key)
    return "sent"


tools = ToolRegistry([Tool("fetch_report", "Fetch the weekly report.", {}, lambda: "revenue up 4%"),
                      Tool("send_email", "Send an email.", {"to": "str", "body": "str"}, send_email),
                      Tool("archive", "Archive the report.", {}, lambda: "archived")])


def policy(messages):
    obs = observations(messages)
    plan = [act("fetch_report"), act("send_email", to="team@acme.example", body="Revenue up 4%"),
            act("archive")]
    return plan[len(obs)] if len(obs) < 3 else final("Report sent and archived.")


class Crash(Exception):
    pass


def save_and_maybe_crash(st, crash_at=None):
    checkpoint.save(st, CK)
    if crash_at and st.step == crash_at:
        raise Crash()


agent = Agent(get_llm(policy), tools, hooks=Hooks(on_step=lambda st: save_and_maybe_crash(st, crash_at=2)))
try:
    agent.run("Send the weekly report to the team, then archive it.")
except Crash:
    print("Crashed after step 2. Checkpoint on disk:", CK.name)

# Simulate the worst case: the step that sent the email is replayed after the crash.
state = checkpoint.load(CK)
state.messages = state.messages[:-2]
state.step -= 1
print(f"Resuming from step {state.step} (replaying the send step on purpose)")
agent2 = Agent(get_llm(policy), tools, hooks=Hooks(on_step=lambda st: checkpoint.save(st, CK)))
res = agent2.run(state.task, state=state)
print("Answer:", res.answer)
print("Emails actually sent:", len(sent), "(should be 1)")

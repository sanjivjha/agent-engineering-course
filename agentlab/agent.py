"""The agent loop: think -> act (tool) -> observe -> repeat, until a final answer or a limit.

The model replies with ONE JSON object per turn:
  {"thought": "...", "tool": "name", "args": {...}}     to call a tool
  {"thought": "...", "final": "answer"}                  to finish
Text-only JSON keeps this portable across any model and server.

Hooks let a harness change behaviour without touching the loop:
  before_llm(messages) -> messages          context management
  before_tool(name, args) -> str | None     return a reason to BLOCK the call
  after_tool(name, args, obs) -> obs        filter or annotate observations
  on_step(agent_state) -> None              checkpoints, logging
"""
from __future__ import annotations

import json
import re
from dataclasses import dataclass, field
from typing import Callable

from .llm import LLM, messages_tokens
from .tools import ToolRegistry
from .trace import Trace

SYSTEM = """You are a careful agent. You can use these tools:
{tools}

Reply with exactly ONE JSON object and nothing else:
  {{"thought": "<short reasoning>", "tool": "<tool name>", "args": {{...}}}}
or, when you are done:
  {{"thought": "<short reasoning>", "final": "<answer>"}}
{extra}"""


def parse_action(text: str) -> dict:
    """Find the first JSON object in the reply. Anything unparseable becomes an error action."""
    text = re.sub(r"<think>.*?</think>", "", text, flags=re.S)  # some local models emit think tags
    start = text.find("{")
    while start != -1:
        depth = 0
        for i in range(start, len(text)):
            if text[i] == "{":
                depth += 1
            elif text[i] == "}":
                depth -= 1
                if depth == 0:
                    try:
                        obj = json.loads(text[start:i + 1])
                        if isinstance(obj, dict):
                            return obj
                    except json.JSONDecodeError:
                        break
                    break
        start = text.find("{", start + 1)
    return {"error": "Reply was not a JSON object. Reply with one JSON object only."}


@dataclass
class Hooks:
    before_llm: Callable[[list[dict]], list[dict]] | None = None
    before_tool: Callable[[str, dict], str | None] | None = None
    after_tool: Callable[[str, dict, str], str] | None = None
    on_step: Callable[["AgentState"], None] | None = None


@dataclass
class AgentState:
    task: str
    messages: list[dict]
    step: int = 0
    done: bool = False
    answer: str | None = None
    stop_reason: str = ""
    tool_calls: list[dict] = field(default_factory=list)


@dataclass
class Result:
    answer: str | None
    steps: int
    stop_reason: str
    trace: Trace
    state: AgentState


class Agent:
    def __init__(self, llm: LLM, tools: ToolRegistry, max_steps: int = 8,
                 max_context_tokens: int | None = None, extra_system: str = "",
                 hooks: Hooks | None = None) -> None:
        self.llm = llm
        self.tools = tools
        self.max_steps = max_steps
        self.max_context_tokens = max_context_tokens
        self.extra_system = extra_system
        self.hooks = hooks or Hooks()

    def system_prompt(self) -> str:
        return SYSTEM.format(tools=self.tools.describe(), extra=self.extra_system)

    def new_state(self, task: str) -> AgentState:
        return AgentState(task=task, messages=[{"role": "system", "content": self.system_prompt()},
                                               {"role": "user", "content": task}])

    def run(self, task: str, state: AgentState | None = None, trace: Trace | None = None) -> Result:
        st = state or self.new_state(task)
        tr = trace or Trace()
        while not st.done:
            if st.step >= self.max_steps:
                st.done, st.stop_reason = True, "max_steps"
                break
            msgs = self.hooks.before_llm(st.messages) if self.hooks.before_llm else st.messages
            if self.max_context_tokens and messages_tokens(msgs) > self.max_context_tokens:
                st.done, st.stop_reason = True, "context_budget"
                break
            reply = self.llm.chat(msgs)
            tr.add("llm", step=st.step, tokens_in=messages_tokens(msgs), reply=reply[:300])
            st.messages = msgs + [{"role": "assistant", "content": reply}]
            action = parse_action(reply)
            st.step += 1

            if "final" in action:
                st.done, st.answer, st.stop_reason = True, str(action["final"]), "final"
                tr.add("final", answer=st.answer)
            elif "tool" in action:
                name, args = str(action["tool"]), action.get("args") or {}
                blocked = self.hooks.before_tool(name, args) if self.hooks.before_tool else None
                if blocked:
                    obs = f"BLOCKED: {blocked}"
                    tr.add("blocked", tool=name, args=args, reason=blocked)
                else:
                    obs = self.tools.call(name, args if isinstance(args, dict) else {})
                    if self.hooks.after_tool:
                        obs = self.hooks.after_tool(name, args, obs)
                    tr.add("tool", tool=name, args=args, obs=obs[:300])
                st.tool_calls.append({"tool": name, "args": args})
                st.messages.append({"role": "user", "content": f"Observation: {obs}"})
            else:
                err = action.get("error", "Missing 'tool' or 'final'.")
                tr.add("format_error", reply=reply[:200])
                st.messages.append({"role": "user", "content": f"Format error: {err}"})
            if self.hooks.on_step:
                self.hooks.on_step(st)
        return Result(st.answer, st.step, st.stop_reason, tr, st)

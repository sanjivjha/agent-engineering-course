"""Context management strategies. Each is a function: messages -> messages.

keep_all            send everything (simple, grows without bound)
sliding_window(n)   keep system + task + last n messages (cheap, forgets)
compact(llm, keep)  replace old turns with one summary (keeps gist, BREAKS the cache prefix)
fold()              replace each finished sub-task's turns with its result (keeps structure)

prefix_reuse(prev, new) measures how much of the new prompt starts with the old one.
Provider prompt caches and engine prefix caches only reuse an IDENTICAL prefix.
"""
from __future__ import annotations

from typing import Callable

from .llm import LLM

Messages = list[dict]


def keep_all(messages: Messages) -> Messages:
    return messages


def sliding_window(n: int) -> Callable[[Messages], Messages]:
    def strategy(messages: Messages) -> Messages:
        head, tail = messages[:2], messages[2:]
        return head + tail[-n:]
    return strategy


def compact(llm: LLM | None = None, keep_last: int = 4, trigger: int = 10) -> Callable[[Messages], Messages]:
    """When the history passes `trigger` messages, summarise all but the last `keep_last`."""
    def summarise(msgs: Messages) -> str:
        if llm is None:  # offline fallback: keep the first line of each message
            return " | ".join(m["content"].splitlines()[0][:80] for m in msgs)
        return llm.chat([{"role": "user", "content": "Summarise the key facts and decisions so far in 5 lines:\n\n"
                          + "\n".join(f"{m['role']}: {m['content']}" for m in msgs)}])

    def strategy(messages: Messages) -> Messages:
        head, body = messages[:2], messages[2:]
        if len(body) <= trigger:
            return messages
        old, recent = body[:-keep_last], body[-keep_last:]
        return head + [{"role": "user", "content": "Summary of earlier steps: " + summarise(old)}] + recent
    return strategy


def fold(marker: str = "SUBTASK DONE:") -> Callable[[Messages], Messages]:
    """Collapse every finished sub-task (ending in an observation that starts with `marker`)
    into a single line holding only its result. Earlier messages stay byte-identical."""
    def strategy(messages: Messages) -> Messages:
        head, body = messages[:2], messages[2:]
        out: Messages = []
        start = 0
        for i, m in enumerate(body):
            if m["role"] == "user" and marker in m["content"]:
                result = m["content"].split(marker, 1)[1].strip()
                out.append({"role": "user", "content": f"[folded {i - start + 1} messages] {marker} {result}"})
                start = i + 1
        return head + out + body[start:]
    return strategy


def prefix_reuse(prev: Messages, new: Messages) -> float:
    """Share of the new prompt (in characters) that is an exact prefix of the previous prompt."""
    a = "".join(m["role"] + m["content"] for m in prev)
    b = "".join(m["role"] + m["content"] for m in new)
    n = 0
    for x, y in zip(a, b):
        if x != y:
            break
        n += 1
    return n / max(1, len(b))

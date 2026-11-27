"""LLM clients: a deterministic mock (no key, no network) and any OpenAI-compatible server.

Mode is chosen by the AGENTLAB_MODE environment variable:
  mock (default)  scripted responses from the lab, so every lab runs offline
  real            POST to an OpenAI-compatible /chat/completions endpoint
                  AGENTLAB_BASE_URL  default http://localhost:11434/v1  (Ollama)
                  AGENTLAB_MODEL     default qwen3:4b
                  AGENTLAB_API_KEY   optional; read from the environment, never printed
"""
from __future__ import annotations

import json
import os
import urllib.request
from typing import Callable, Iterable

Message = dict  # {"role": "system"|"user"|"assistant", "content": str}


def approx_tokens(text: str) -> int:
    """Rough token count (about 4 characters per token for English)."""
    return max(1, len(text) // 4)


def messages_tokens(messages: Iterable[Message]) -> int:
    return sum(approx_tokens(m["content"]) + 4 for m in messages)


class LLM:
    """Base class: keeps usage counters so labs can report cost."""

    def __init__(self) -> None:
        self.calls = 0
        self.tokens_in = 0
        self.tokens_out = 0

    def _account(self, messages: list[Message], out: str) -> None:
        self.calls += 1
        self.tokens_in += messages_tokens(messages)
        self.tokens_out += approx_tokens(out)

    def chat(self, messages: list[Message], temperature: float = 0.0) -> str:
        raise NotImplementedError

    def cost(self, usd_per_m_in: float = 3.0, usd_per_m_out: float = 15.0) -> float:
        return self.tokens_in / 1e6 * usd_per_m_in + self.tokens_out / 1e6 * usd_per_m_out

    def usage(self) -> str:
        return f"{self.calls} calls, ~{self.tokens_in} tokens in, ~{self.tokens_out} tokens out"


class MockLLM(LLM):
    """Answers with a policy function: policy(messages) -> text. Fully deterministic."""

    def __init__(self, policy: Callable[[list[Message]], str]) -> None:
        super().__init__()
        self.policy = policy

    def chat(self, messages: list[Message], temperature: float = 0.0) -> str:
        out = self.policy(messages)
        self._account(messages, out)
        return out


class Scripted:
    """A policy that returns the next item of a fixed script each call (cycles at the end)."""

    def __init__(self, replies: list[str]) -> None:
        self.replies = replies
        self.i = 0

    def __call__(self, messages: list[Message]) -> str:
        out = self.replies[min(self.i, len(self.replies) - 1)]
        self.i += 1
        return out


class OpenAICompatLLM(LLM):
    def __init__(self, base_url: str | None = None, model: str | None = None) -> None:
        super().__init__()
        self.base_url = (base_url or os.environ.get("AGENTLAB_BASE_URL", "http://localhost:11434/v1")).rstrip("/")
        self.model = model or os.environ.get("AGENTLAB_MODEL", "qwen3:4b")

    def chat(self, messages: list[Message], temperature: float = 0.0) -> str:
        body = json.dumps({"model": self.model, "messages": messages, "temperature": temperature}).encode()
        req = urllib.request.Request(self.base_url + "/chat/completions", data=body,
                                     headers={"Content-Type": "application/json"})
        key = os.environ.get("AGENTLAB_API_KEY")
        if key:
            req.add_header("Authorization", "Bearer " + key)
        with urllib.request.urlopen(req, timeout=300) as r:
            data = json.loads(r.read())
        out = data["choices"][0]["message"]["content"] or ""
        self._account(messages, out)
        return out


def get_llm(mock_policy: Callable[[list[Message]], str]) -> LLM:
    """Every lab calls this. Mock by default; real model when AGENTLAB_MODE=real."""
    if os.environ.get("AGENTLAB_MODE", "mock") == "real":
        return OpenAICompatLLM()
    return MockLLM(mock_policy)


def is_mock(llm: LLM) -> bool:
    return isinstance(llm, MockLLM)

"""agentlab: a small, dependency-free library for learning how AI agents work.

Every piece is short enough to read in one sitting. Nothing here is a production framework.
"""
from .agent import Agent, AgentState, Hooks, Result, parse_action
from .llm import LLM, MockLLM, OpenAICompatLLM, Scripted, approx_tokens, get_llm, is_mock, messages_tokens
from .tools import Tool, ToolRegistry, calculator
from .trace import Trace

__all__ = ["Agent", "AgentState", "Hooks", "Result", "parse_action", "LLM", "MockLLM", "OpenAICompatLLM",
           "Scripted", "approx_tokens", "get_llm", "is_mock", "messages_tokens", "Tool", "ToolRegistry",
           "calculator", "Trace"]

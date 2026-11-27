"""L01: one LLM call. Messages, roles, tokens and cost.

Run:  python labs/l01_llm_call.py              (mock, no key)
      AGENTLAB_MODE=real python labs/l01_llm_call.py   (your model)
"""
from _common import header
from agentlab import approx_tokens, get_llm, messages_tokens

header("L01 one LLM call")

messages = [
    {"role": "system", "content": "You are a concise assistant. Answer in one sentence."},
    {"role": "user", "content": "What is the KV cache in a transformer?"},
]
llm = get_llm(lambda m: "It stores the keys and values of earlier tokens so each new token does not recompute them.")
reply = llm.chat(messages)
print("Reply:", reply)
print("Prompt tokens (approx):", messages_tokens(messages), "| reply tokens:", approx_tokens(reply))

# Cost of the same call at scale. Prices are examples: change them to your provider's.
per_call = llm.cost(usd_per_m_in=3.0, usd_per_m_out=15.0)
print(f"Cost per call ≈ ${per_call:.6f}; per million calls ≈ ${per_call * 1e6:,.0f}")

# Multi-turn: the model has no memory. YOU resend the whole history every turn.
messages += [{"role": "assistant", "content": reply}, {"role": "user", "content": "Why does it use memory?"}]
print("Turn 2 prompt tokens:", messages_tokens(messages), "(history is resent: cost grows every turn)")

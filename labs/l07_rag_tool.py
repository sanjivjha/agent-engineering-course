"""L07: retrieval as a tool. BM25 search over data/docs, answers with citations, a grounding check.

Agentic RAG: the agent decides WHAT to search and can search again if results are poor.
"""
import re

from _common import DOCS, act, final, header, observations
from agentlab import Agent, Tool, ToolRegistry, get_llm
from agentlab.guard import grounded
from agentlab.retrieval import BM25, load_chunks

header("L07 retrieval as a tool")

chunks = [c for c in load_chunks(DOCS) if not c[0].startswith("vendor")]
index = BM25([text for _, text in chunks])


def search(query: str) -> str:
    hits = index.search(query, k=2)
    return "\n".join(f"[{chunks[i][0]}] {chunks[i][1][:400]}" for i, _ in hits) or "no results"


tools = ToolRegistry([Tool("search_docs", "Keyword search over company policies. Returns [source] snippets.",
                           {"query": "str"}, search)])


def policy(messages):
    obs = observations(messages)
    if not obs:
        return act("search_docs", "find hotel limits", query="hotel limit per night London")
    src = re.match(r"\[(.+?)\]", obs[0])
    if "250 USD per night in London" in obs[0] and src:
        return final(f"The hotel limit in London is 250 USD per night [{src.group(1)}].")
    return final("I could not find it in the documents.")


res = Agent(get_llm(policy), tools).run("What is the hotel limit in London?")
print("Answer:", res.answer)
sources = [o for o in observations(res.state.messages)]
print("Grounded in retrieved text:", grounded(res.answer or "", sources))
print("Ungrounded example:", grounded("The hotel limit in London is 400 USD with free breakfast.", sources))
print("\nNext steps in real systems: hybrid search (BM25 + embeddings), a reranker, and measuring recall@k.")

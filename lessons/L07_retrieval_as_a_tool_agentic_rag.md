# L07: Retrieval as a tool (agentic RAG)

**Level:** 3 Knowledge and memory · **Time:** 1 h · **Lab:** [`labs/l07_rag_tool.py`](../labs/l07_rag_tool.py)

## Why it matters

Most enterprise agents are mainly retrieval plus reasoning. Getting the right text in front of the model matters more than the model.

## Key ideas

- Chunk documents, index them (BM25 keyword and/or embeddings), retrieve the top k, and answer with citations.
- Agentic RAG: the agent chooses queries, reads results, and searches again if they are weak.
- Hybrid search (keywords + vectors) plus a reranker usually beats vectors alone on business text.
- Measure retrieval separately (recall@k) from answering (is the answer supported by the retrieved text?).
- Grounding checks catch invented numbers. Every number in an answer should appear in a source.
- Structured data (SQL) needs a different check: run the query; string match is not enough.

## Run the lab

```bash
python labs/l07_rag_tool.py                       # mock mode, no key
AGENTLAB_MODE=real python labs/l07_rag_tool.py   # your model (see README)
```

## Exercises

1. Write 10 questions with known answers over data/docs and measure recall@2.
2. Add your own documents and a second search tool that filters by file.
3. In real mode, ask a question the docs cannot answer. Does the agent say so?

## Read

- [RAG paper (arXiv 2005.11401)](https://arxiv.org/abs/2005.11401)
- [Lost in the Middle (arXiv 2307.03172)](https://arxiv.org/abs/2307.03172)

## Check yourself

1. Why measure retrieval and answering separately?
2. What does a reranker add?
3. What is a cheap grounding check?
4. What should the agent do when retrieval finds nothing?

When you can answer these without notes, tick L07 in [TRACKER.md](../TRACKER.md).

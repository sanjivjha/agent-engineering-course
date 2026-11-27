"""L19a: the L03 agent in LangChain v1 / LangGraph.

Our concept         -> LangChain/LangGraph
Agent.run loop      -> create_agent(...) builds a LangGraph graph (model node <-> tools node)
Tool                -> @tool function (docstring = description, type hints = schema)
checkpoint (L10)    -> checkpointer=InMemorySaver() + thread_id (swap for a database saver)
Hooks (L08/L11)     -> middleware=[...] (e.g. human-in-the-loop, summarisation, call limits)

pip install langchain langgraph langchain-openai      (tested: langchain 1.5, langgraph 1.2)
"""
from _framework import API_KEY, BASE_URL, MODEL, REAL, SYSTEM, TASK, built, calc, header, missing, price_of

header("L19a LangChain / LangGraph")
try:
    from langchain.agents import create_agent
    from langchain.tools import tool
    from langchain_openai import ChatOpenAI
    from langgraph.checkpoint.memory import InMemorySaver
except ImportError:
    missing("langchain langgraph langchain-openai")


@tool
def get_price(product: str) -> str:
    """Unit price in USD of a product by name, e.g. 'widget'."""
    return price_of(product)


@tool
def calculator(expression: str) -> str:
    """Evaluate an arithmetic expression, e.g. '4.2*250'."""
    return calc(expression)


model = ChatOpenAI(model=MODEL, base_url=BASE_URL, api_key=API_KEY, temperature=0)
agent = create_agent(model, tools=[get_price, calculator], system_prompt=SYSTEM, checkpointer=InMemorySaver())

if not REAL:
    built("a LangGraph agent with 2 tools and an in-memory checkpointer")
else:
    config = {"configurable": {"thread_id": "lesson-19"}}   # same thread id = resumable conversation
    result = agent.invoke({"messages": [{"role": "user", "content": TASK}]}, config=config)
    for m in result["messages"]:
        calls = getattr(m, "tool_calls", None)
        print(f"  [{m.type:<9}] {calls or str(m.content)[:100]}")
    print("Answer:", result["messages"][-1].content)

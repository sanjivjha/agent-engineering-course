"""L19c: the L03 agent in smolagents (Hugging Face), plus the idea of a CODE agent.

Our concept         -> smolagents
Agent + loop        -> ToolCallingAgent(tools, model, max_steps=...).run(task)
Tool                -> @tool function (needs a docstring with an Args: section)
JSON actions (L03)  -> ToolCallingAgent uses JSON tool calls, like our loop
code actions        -> CodeAgent writes Python that calls the tools (fewer steps, but needs a sandbox)

pip install smolagents openai      (tested: 1.26)
"""
from _framework import API_KEY, BASE_URL, MODEL, REAL, TASK, built, calc, header, missing, price_of

header("L19c smolagents")
try:
    from smolagents import CodeAgent, OpenAIServerModel, ToolCallingAgent, tool
except ImportError:
    missing("smolagents openai")


@tool
def get_price(product: str) -> str:
    """Unit price in USD of a product by name.

    Args:
        product: the product name, e.g. 'widget'.
    """
    return price_of(product)


@tool
def calculator(expression: str) -> str:
    """Evaluate an arithmetic expression.

    Args:
        expression: for example '4.2*250'.
    """
    return calc(expression)


model = OpenAIServerModel(model_id=MODEL, api_base=BASE_URL, api_key=API_KEY)
json_agent = ToolCallingAgent(tools=[get_price, calculator], model=model, max_steps=6)
code_agent = CodeAgent(tools=[get_price, calculator], model=model, max_steps=6)  # runs model-written Python

if not REAL:
    built("a ToolCallingAgent and a CodeAgent with 2 tools")
    print("Note: CodeAgent executes code the model writes. Use its sandboxed executors for anything real.")
else:
    print("ToolCallingAgent:", json_agent.run(TASK))
    print("CodeAgent:       ", code_agent.run(TASK))

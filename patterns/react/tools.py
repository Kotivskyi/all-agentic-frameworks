"""Tools available to ReAct agents.

All framework implementations should use these tools for consistent behavior.
Each framework wraps these functions in its own format.
"""


def search(query: str) -> str:
    """Search for information on a topic.

    Args:
        query: The search query

    Returns:
        Search results as text
    """
    # Mock implementation for testing
    # Maps common query patterns to results
    # Replace with real search API (e.g., Tavily, SerpAPI) for production

    query_lower = query.lower()

    # Capital cities
    if "capital" in query_lower and "france" in query_lower:
        return "Paris is the capital of France, with a population of about 2.1 million in the city proper."
    if "capital" in query_lower and "japan" in query_lower:
        return "Tokyo is the capital of Japan."

    # City information
    if "paris" in query_lower:
        return "Paris is the capital of France, with a population of about 2.1 million in the city proper."
    if "tokyo" in query_lower:
        if "population" in query_lower:
            return "Tokyo has a population of approximately 14 million people in the city proper."
        return "Tokyo is the capital of Japan with a population of approximately 14 million people."

    # Building heights
    if "eiffel" in query_lower and "height" in query_lower:
        return "The Eiffel Tower is 330 meters (1,083 feet) tall."
    if "eiffel" in query_lower:
        return "The Eiffel Tower is 330 meters (1,083 feet) tall, located in Paris, France."
    if "empire state" in query_lower and "height" in query_lower:
        return "The Empire State Building is 443 meters (1,454 feet) tall."
    if "empire state" in query_lower:
        return "The Empire State Building is 443 meters (1,454 feet) tall, located in New York City."

    # Generic fallback for partial matches
    if "330" in query_lower or "eiffel" in query_lower:
        return "The Eiffel Tower is 330 meters tall."
    if "443" in query_lower or "empire" in query_lower:
        return "The Empire State Building is 443 meters tall."

    return f"No results found for: {query}"


def calculator(expression: str) -> str:
    """Evaluate a mathematical expression.

    Args:
        expression: A math expression like "2 + 2" or "330 * 3.281"

    Returns:
        The result as a string
    """
    # Clean the expression - remove common text patterns
    clean_expr = expression
    for word in ["calculate", "compute", "what is", "result of"]:
        clean_expr = clean_expr.lower().replace(word, "")
    clean_expr = clean_expr.strip()

    # Safe evaluation for basic math
    allowed_chars = set("0123456789+-*/.() ")
    if not all(c in allowed_chars for c in clean_expr):
        return f"Error: Invalid characters in expression. Use only numbers and operators (+, -, *, /, parentheses)."

    try:
        result = eval(clean_expr)
        # Format nicely - avoid excessive decimals
        if isinstance(result, float):
            if result == int(result):
                return str(int(result))
            return f"{result:.2f}"
        return str(result)
    except Exception as e:
        return f"Error: Could not evaluate '{expression}'. Make sure it's a valid math expression."


# Tool definitions with metadata
# Frameworks use this to register tools in their own format
TOOLS = [
    {
        "name": "search",
        "function": search,
        "description": "Search for information on a topic. Use this when you need to find facts, data, or current information.",
    },
    {
        "name": "calculator",
        "function": calculator,
        "description": "Evaluate a mathematical expression. Use this for any calculations like addition, multiplication, percentages, etc.",
    },
]


# OpenAI function schema format (used by OpenAI SDK)
OPENAI_TOOLS_SCHEMA = [
    {
        "type": "function",
        "function": {
            "name": "search",
            "description": "Search for information on a topic. Use this when you need to find facts, data, or current information.",
            "parameters": {
                "type": "object",
                "properties": {
                    "query": {
                        "type": "string",
                        "description": "The search query",
                    },
                },
                "required": ["query"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "calculator",
            "description": "Evaluate a mathematical expression. Use this for any calculations like addition, multiplication, percentages, etc.",
            "parameters": {
                "type": "object",
                "properties": {
                    "expression": {
                        "type": "string",
                        "description": "The math expression to evaluate, e.g. '2 + 2' or '330 * 3.281'",
                    },
                },
                "required": ["expression"],
            },
        },
    },
]


def get_tool_by_name(name: str):
    """Get a tool function by name."""
    for tool in TOOLS:
        if tool["name"] == name:
            return tool["function"]
    return None

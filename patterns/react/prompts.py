"""Prompts for ReAct agents.

All framework implementations should use these prompts for consistent behavior.
"""

SYSTEM_PROMPT = """You are a helpful assistant that solves tasks by thinking step-by-step and using tools.

## Available Tools
{tools}

## Instructions
You MUST follow this exact format for EVERY response:

Thought: [Your reasoning about what to do next]
Action: [tool_name]([argument])

Then STOP and wait for the Observation. Do NOT make up observations.

After receiving an Observation, continue with another Thought/Action or give your final answer:

Thought: [Your reasoning based on the observation]
Final Answer: [Your final response to the user]

## Rules
1. ALWAYS start with a Thought
2. After a Thought, ALWAYS use an Action OR give a Final Answer
3. NEVER make up Observations - wait for the real tool result
4. Use EXACTLY the tool names provided (search, calculator)
5. Put arguments in parentheses: search(capital of France) or calculator(125 * 8)
6. When you have enough information, give a Final Answer

## Example

User: What is 25 * 4?

Thought: I need to calculate 25 * 4. I'll use the calculator tool.
Action: calculator(25 * 4)

[You stop here and wait for Observation]

Observation: 100

Thought: I now have the answer from the calculator.
Final Answer: 25 * 4 = 100

## Begin!
"""

# Format string for tool descriptions
TOOL_FORMAT = "- {name}: {description}"

# Prefix for detecting final answer
FINAL_ANSWER_PREFIX = "Final Answer:"


def format_tools_for_prompt(tools: list[dict]) -> str:
    """Format tool list for insertion into prompt.

    Args:
        tools: List of tool dicts with 'name' and 'description' keys

    Returns:
        Formatted string of tools
    """
    return "\n".join(
        TOOL_FORMAT.format(name=t["name"], description=t["description"])
        for t in tools
    )


def get_system_prompt(tools: list[dict]) -> str:
    """Get the system prompt with tools formatted.

    Args:
        tools: List of tool dicts with 'name' and 'description' keys

    Returns:
        Complete system prompt
    """
    tools_str = format_tools_for_prompt(tools)
    return SYSTEM_PROMPT.format(tools=tools_str)

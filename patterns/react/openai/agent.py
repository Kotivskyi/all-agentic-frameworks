"""OpenAI SDK implementation of the ReAct pattern."""

import json
import re
import sys
from pathlib import Path

# Add project root to path
project_root = Path(__file__).parent.parent.parent.parent
sys.path.insert(0, str(project_root))

from shared.base import BaseAgent, AgentResult
from shared.config import get_llm_config
from shared.tracing import setup_openai_tracing
from patterns.react.tools import TOOLS, OPENAI_TOOLS_SCHEMA, get_tool_by_name
from patterns.react.prompts import get_system_prompt, FINAL_ANSWER_PREFIX


def parse_text_tool_calls(text: str) -> list[dict]:
    """Parse tool calls from text output (for models without function calling).

    Looks for patterns like:
    - Action: tool_name(arg)
    - Action: tool_name("arg")
    - Action: [tool_name(arg="value")]
    """
    tool_calls = []
    # Match Action: tool_name(...) patterns
    patterns = [
        r'Action:\s*\[(\w+)\]\(([^)]*)\)',  # Markdown link: [search](query="...")
        r'Action:\s*\[?(\w+)\(([^)]*)\)\]?',  # Standard: search(...) or [search(...)]
        r'Action:\s*(\w+)\s*\(([^)]*)\)',  # Spaced: search (...)
    ]

    for pattern in patterns:
        matches = re.findall(pattern, text, re.IGNORECASE)
        for match in matches:
            tool_name = match[0]
            args_str = match[1]

            # Parse arguments
            args = {}
            # Try key=value format
            kv_matches = re.findall(r'(\w+)\s*=\s*["\']?([^"\'`,\)]+)["\']?', args_str)
            if kv_matches:
                args = {k: v.strip() for k, v in kv_matches}
            elif args_str.strip():
                # Single argument - try to determine which param
                arg_value = args_str.strip().strip('"\'')
                if tool_name == "search":
                    args = {"query": arg_value}
                elif tool_name == "calculator":
                    args = {"expression": arg_value}
                else:
                    args = {"input": arg_value}

            tool_calls.append({"name": tool_name, "args": args})

        # If we found matches with this pattern, don't try other patterns
        if tool_calls:
            break

    return tool_calls


class ReactAgent(BaseAgent):
    """ReAct agent using OpenAI SDK with function calling."""

    def __init__(self, max_iterations: int = 10):
        self.client = setup_openai_tracing()
        self.config = get_llm_config()
        self.max_iterations = max_iterations

    def _execute_tool(self, tool_name: str, args: dict) -> str:
        """Execute a tool with given arguments."""
        import inspect
        func = get_tool_by_name(tool_name)
        if not func:
            return f"Unknown tool: {tool_name}"

        sig = inspect.signature(func)
        valid_args = {k: v for k, v in args.items() if k in sig.parameters}
        try:
            if valid_args:
                return func(**valid_args)
            elif args:
                return func(list(args.values())[0])
            else:
                return "Error: No arguments provided"
        except Exception as e:
            return f"Error calling {tool_name}: {e}"

    def _run(self, task: str) -> AgentResult:
        messages = [
            {"role": "system", "content": get_system_prompt(TOOLS)},
            {"role": "user", "content": task}
        ]
        steps = []
        total_tokens = 0

        for i in range(self.max_iterations):
            response = self.client.chat.completions.create(
                model=self.config.model_name,
                messages=messages,
                tools=OPENAI_TOOLS_SCHEMA,
            )

            # Track token usage
            if response.usage:
                total_tokens += response.usage.total_tokens

            message = response.choices[0].message
            content = message.content or ""

            # Check for API-level tool calls first
            if message.tool_calls:
                messages.append(message)
                for tool_call in message.tool_calls:
                    try:
                        args = json.loads(tool_call.function.arguments)
                    except json.JSONDecodeError:
                        args = {"raw": tool_call.function.arguments}

                    result = self._execute_tool(tool_call.function.name, args)
                    steps.append({
                        "iteration": i + 1,
                        "tool": tool_call.function.name,
                        "args": args,
                        "result": result
                    })
                    messages.append({
                        "role": "tool",
                        "tool_call_id": tool_call.id,
                        "content": result
                    })
                continue

            # Check if model is using text-based ReAct format
            text_tool_calls = parse_text_tool_calls(content)

            if text_tool_calls and FINAL_ANSWER_PREFIX not in content:
                # Execute text-based tool calls
                messages.append(message)
                observation_parts = []
                for tc in text_tool_calls:
                    result = self._execute_tool(tc["name"], tc["args"])
                    steps.append({
                        "iteration": i + 1,
                        "tool": tc["name"],
                        "args": tc["args"],
                        "result": result
                    })
                    observation_parts.append(f"Observation: {result}")

                # Add observation as assistant context
                messages.append({
                    "role": "user",
                    "content": "\n".join(observation_parts) + "\n\nContinue with your reasoning."
                })
                continue

            # No tool calls and has Final Answer - we're done
            if FINAL_ANSWER_PREFIX in content:
                final_answer = content.split(FINAL_ANSWER_PREFIX)[-1].strip()
                return AgentResult(
                    output=final_answer,
                    steps=steps,
                    metadata={
                        "iterations": i + 1,
                        "model": self.config.model_name,
                        "tokens": total_tokens
                    }
                )

            # No tool calls and no final answer - return content as is
            return AgentResult(
                output=content,
                steps=steps,
                metadata={
                    "iterations": i + 1,
                    "model": self.config.model_name,
                    "tokens": total_tokens
                }
            )

        # Max iterations reached
        return AgentResult(
            output="Max iterations reached without final answer",
            steps=steps,
            metadata={
                "iterations": self.max_iterations,
                "model": self.config.model_name,
                "tokens": total_tokens
            }
        )


if __name__ == "__main__":
    # Quick test
    agent = ReactAgent()
    result = agent.run("What is the capital of France?")
    print(f"Output: {result.output}")
    print(f"Steps: {result.steps}")
    print(f"Metadata: {result.metadata}")

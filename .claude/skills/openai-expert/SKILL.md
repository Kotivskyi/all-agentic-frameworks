---
name: openai-expert
description: Expert guidance on OpenAI Python SDK. Covers chat completions, function calling, streaming, and building agents with the OpenAI API. Use when implementing OpenAI-based agents, working with function calling, or using the OpenAI Python SDK.
---

# OpenAI SDK Expert

## Instructions

When helping with OpenAI SDK implementations in this repo:

1. Follow the `BaseAgent` interface from `shared/base.py`
2. Use `setup_openai_tracing()` from `shared/tracing.py` for Langfuse integration
3. Use `get_llm_config()` from `shared/config.py` for LLM settings
4. Return `AgentResult` with output, steps, and metadata

## Core Concepts

### Chat Completions
```python
from openai import OpenAI

client = OpenAI()
response = client.chat.completions.create(
    model="gpt-4",
    messages=[
        {"role": "system", "content": "You are a helpful assistant."},
        {"role": "user", "content": "Hello!"}
    ]
)
print(response.choices[0].message.content)
```

### Function Calling
```python
tools = [
    {
        "type": "function",
        "function": {
            "name": "search",
            "description": "Search for information",
            "parameters": {
                "type": "object",
                "properties": {
                    "query": {"type": "string", "description": "Search query"}
                },
                "required": ["query"]
            }
        }
    }
]

response = client.chat.completions.create(
    model="gpt-4",
    messages=messages,
    tools=tools,
    tool_choice="auto"
)

# Check if model wants to call a function
if response.choices[0].message.tool_calls:
    tool_call = response.choices[0].message.tool_calls[0]
    function_name = tool_call.function.name
    arguments = json.loads(tool_call.function.arguments)

    # Execute the function
    result = execute_function(function_name, arguments)

    # Send result back to model
    messages.append(response.choices[0].message)
    messages.append({
        "role": "tool",
        "tool_call_id": tool_call.id,
        "content": result
    })
```

### Agent Loop Pattern
```python
def run_agent(task: str, max_iterations: int = 10) -> str:
    messages = [
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": task}
    ]

    for _ in range(max_iterations):
        response = client.chat.completions.create(
            model="gpt-4",
            messages=messages,
            tools=tools,
        )

        message = response.choices[0].message

        # No tool calls - we have the final answer
        if not message.tool_calls:
            return message.content

        # Process tool calls
        messages.append(message)
        for tool_call in message.tool_calls:
            result = execute_tool(tool_call)
            messages.append({
                "role": "tool",
                "tool_call_id": tool_call.id,
                "content": result
            })

    return "Max iterations reached"
```

### Streaming
```python
stream = client.chat.completions.create(
    model="gpt-4",
    messages=messages,
    stream=True
)

for chunk in stream:
    if chunk.choices[0].delta.content:
        print(chunk.choices[0].delta.content, end="")
```

## Implementation Template

```python
import json
from shared.base import BaseAgent, AgentResult
from shared.config import get_llm_config
from shared.tracing import setup_openai_tracing
from patterns.react.tools import TOOLS, OPENAI_TOOLS_SCHEMA, get_tool_by_name
from patterns.react.prompts import get_system_prompt


class ReactAgent(BaseAgent):
    def __init__(self, max_iterations: int = 10):
        self.client = setup_openai_tracing()
        self.config = get_llm_config()
        self.max_iterations = max_iterations

    def _run(self, task: str) -> AgentResult:
        messages = [
            {"role": "system", "content": get_system_prompt(TOOLS)},
            {"role": "user", "content": task}
        ]
        steps = []

        for i in range(self.max_iterations):
            response = self.client.chat.completions.create(
                model=self.config.model_name,
                messages=messages,
                tools=OPENAI_TOOLS_SCHEMA,
            )

            message = response.choices[0].message

            # No tool calls - final answer
            if not message.tool_calls:
                return AgentResult(
                    output=message.content,
                    steps=steps,
                    metadata={
                        "iterations": i + 1,
                        "model": self.config.model_name
                    }
                )

            # Process tool calls
            messages.append(message)
            for tool_call in message.tool_calls:
                func = get_tool_by_name(tool_call.function.name)
                args = json.loads(tool_call.function.arguments)
                result = func(**args) if func else "Unknown tool"

                steps.append({
                    "tool": tool_call.function.name,
                    "args": args,
                    "result": result
                })

                messages.append({
                    "role": "tool",
                    "tool_call_id": tool_call.id,
                    "content": result
                })

        return AgentResult(
            output="Max iterations reached",
            steps=steps,
            metadata={"iterations": self.max_iterations}
        )
```

## Best Practices

### Token Usage Tracking
```python
response = client.chat.completions.create(...)
tokens = {
    "prompt": response.usage.prompt_tokens,
    "completion": response.usage.completion_tokens,
    "total": response.usage.total_tokens
}
```

### Error Handling
```python
from openai import APIError, RateLimitError

try:
    response = client.chat.completions.create(...)
except RateLimitError:
    time.sleep(60)
    # Retry
except APIError as e:
    print(f"API error: {e}")
```

### Parallel Tool Calls
OpenAI can request multiple tool calls in one response. Handle them all:
```python
for tool_call in message.tool_calls:
    # Process each tool call
    ...
```

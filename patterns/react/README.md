# ReAct Pattern

**Reasoning + Acting** - The agent iteratively thinks about what to do, takes an action, observes the result, and repeats until the task is complete.

## How It Works

1. **Thought**: Agent reasons about the current state and what to do next
2. **Action**: Agent selects and executes an action (tool call)
3. **Observation**: Agent observes the result of the action
4. **Repeat**: Loop continues until task is complete or max iterations reached

## When to Use

- Tasks requiring multiple steps of reasoning
- Problems where intermediate results inform next steps
- Situations needing tool use with reasoning about results

## Example Flow

```
Task: "What is the weather in the capital of France?"

Thought: I need to find the capital of France first.
Action: search("capital of France")
Observation: Paris is the capital of France.

Thought: Now I need to get the weather in Paris.
Action: weather("Paris")
Observation: Currently 15°C and sunny.

Thought: I have all the information needed.
Final Answer: The weather in Paris, the capital of France, is 15°C and sunny.
```

## Implementations

| Framework | Status | Notes |
|-----------|--------|-------|
| LangChain | Planned | Uses `create_react_agent` |
| AutoGen | Planned | Custom ReAct loop with AssistantAgent |
| OpenAI SDK | Planned | Function calling with reasoning prompt |

## Key Considerations

- **Max iterations**: Prevent infinite loops
- **Tool selection**: Agent must choose appropriate tools
- **Observation parsing**: Handle tool output formats
- **Early stopping**: Detect when task is complete

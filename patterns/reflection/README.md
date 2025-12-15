# Reflection Pattern

**Self-Critique** - The agent generates an output, then reviews and improves its own work.

## How It Works

1. **Initial Generation**: Agent produces a first attempt at the task
2. **Reflection**: Agent critiques its own output
3. **Revision**: Agent improves based on the critique
4. **Repeat** (optional): Multiple rounds of reflection

## When to Use

- Tasks requiring high-quality outputs
- Writing and content generation
- Code generation where correctness matters
- Complex reasoning where first attempts may have errors

## Example Flow

```
Task: "Write a function to check if a number is prime"

Initial Generation:
def is_prime(n):
    for i in range(2, n):
        if n % i == 0:
            return False
    return True

Reflection:
- Missing edge case: n <= 1 should return False
- Inefficient: only need to check up to sqrt(n)
- Missing type hints

Revision:
def is_prime(n: int) -> bool:
    if n <= 1:
        return False
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False
    return True
```

## Implementations

| Framework | Status | Notes |
|-----------|--------|-------|
| LangChain | Planned | Reflection chain or LangGraph cycle |
| AutoGen | Planned | Generator + Critic agents |
| OpenAI SDK | Planned | Two-phase prompting |

## Key Considerations

- **Reflection quality**: Critic must provide actionable feedback
- **Iteration limit**: Avoid infinite improvement loops
- **Stopping criteria**: When is the output "good enough"?
- **Separate roles**: Consider separate generator and critic prompts

# Tool Use Pattern

**Function Calling** - The agent has access to external tools and decides when to use them.

## How It Works

1. **Tool Definition**: Define available tools with descriptions
2. **Task Analysis**: Agent determines if tools are needed
3. **Tool Selection**: Agent chooses appropriate tool(s)
4. **Execution**: Tool is called with agent-provided arguments
5. **Integration**: Agent incorporates tool results into response

## When to Use

- Tasks requiring external data (search, APIs, databases)
- Calculations or data processing
- Actions that affect external systems
- Any task beyond pure text generation

## Example Flow

```
Task: "What's the current stock price of AAPL?"

Available Tools:
- search(query): Search the web
- stock_price(symbol): Get current stock price
- calculator(expression): Evaluate math

Agent Decision: Use stock_price tool
Tool Call: stock_price("AAPL")
Tool Result: {"price": 178.50, "change": "+1.2%"}

Response: The current stock price of AAPL is $178.50, up 1.2% today.
```

## Implementations

| Framework | Status | Notes |
|-----------|--------|-------|
| LangChain | Planned | Tools + AgentExecutor |
| AutoGen | Planned | Function registration |
| OpenAI SDK | Planned | Native function calling |

## Key Considerations

- **Tool descriptions**: Clear descriptions help agent choose correctly
- **Parameter validation**: Validate inputs before tool execution
- **Error handling**: Handle tool failures gracefully
- **Tool composition**: Some tasks need multiple tools
- **Security**: Sanitize inputs, limit tool capabilities

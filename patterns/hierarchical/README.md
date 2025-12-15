# Hierarchical Pattern

**Manager-Worker Structure** - A manager agent delegates tasks to specialized worker agents.

## How It Works

1. **Manager Agent**: Receives task, breaks it down, delegates to workers
2. **Worker Agents**: Execute specific subtasks
3. **Reporting**: Workers report results back to manager
4. **Aggregation**: Manager combines results into final output

## When to Use

- Large tasks that can be parallelized
- When clear task decomposition is possible
- Workflows needing centralized coordination
- Tasks with well-defined subtask boundaries

## Example Flow

```
Task: "Analyze competitor websites and create comparison report"

Manager: Breaking down task...
- Subtask 1: Analyze competitor A
- Subtask 2: Analyze competitor B
- Subtask 3: Analyze competitor C

[Manager -> Worker 1] Analyze competitor A's website
[Manager -> Worker 2] Analyze competitor B's website
[Manager -> Worker 3] Analyze competitor C's website

[Worker 1] Analysis of A complete.
[Worker 2] Analysis of B complete.
[Worker 3] Analysis of C complete.

[Manager] Combining analyses into comparison report...
Final Report: [Comprehensive comparison]
```

## Implementations

| Framework | Status | Notes |
|-----------|--------|-------|
| LangChain | Planned | Supervisor pattern with LangGraph |
| AutoGen | Planned | Hierarchical GroupChat |
| OpenAI SDK | Planned | Manager assistant spawning threads |

## Key Considerations

- **Task decomposition**: Manager must break tasks well
- **Worker specialization**: Workers should have focused roles
- **Parallel vs sequential**: Can subtasks run in parallel?
- **Error handling**: What if a worker fails?
- **Result synthesis**: Manager must effectively combine results

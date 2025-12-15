# Claude Code Instructions for all-agentic-architectures

This repository contains implementations of various agentic AI patterns across multiple frameworks.

## Repository Structure

```
all-agentic-architectures/
├── CLAUDE.md              # This file - repo conventions
├── README.md              # Project overview
├── PLAN.md                # Implementation roadmap
├── requirements.txt       # Python dependencies (use uv)
├── .claude/skills/        # Framework-specific Claude skills
├── shared/                # Common utilities
│   ├── config.py          # LLM configuration (OpenAI-compatible)
│   ├── base.py            # BaseAgent, AgentResult classes
│   ├── tracing.py         # Langfuse setup per framework
│   └── eval_utils.py      # Metrics and eval helpers
└── patterns/              # Agentic patterns
    └── {pattern-name}/
        ├── README.md          # Pattern explanation
        ├── tools.py           # Shared tools for all implementations
        ├── prompts.py         # Shared prompts for all implementations
        ├── run_evals.py       # Evaluation runner
        ├── scenarios.yaml     # Test scenarios
        ├── langchain/
        │   └── agent.py
        ├── autogen/
        │   └── agent.py
        └── openai/
            └── agent.py
```

## Patterns

1. **react** - Reasoning + Acting loop
2. **plan-and-execute** - Upfront planning, then execution
3. **reflection** - Agent reviews its own output
4. **tool-use** - Function calling capabilities
5. **multi-agent** - Orchestrator + specialized agents
6. **hierarchical** - Manager delegates to workers
7. **rag** - Retrieval-augmented generation
8. **human-in-the-loop** - Checkpoints for human approval

## Frameworks

- **LangChain/LangGraph** - Chain composition and graph-based agents
- **AutoGen** - Microsoft's multi-agent framework
- **OpenAI SDK** - Direct OpenAI API with function calling

## Development Workflow

**Always define evals first** - Test-driven development for agents.

### When implementing a pattern:

1. **Start with scenarios** - Create `scenarios.yaml` with at least 10 diverse test cases
2. **Define tools** - Create `tools.py` with functions needed for scenarios
3. **Write prompts** - Create `prompts.py` with system prompts
4. **Implement agents** - Build each framework implementation
5. **Run evals** - Validate all implementations pass scenarios

### Scenario Design Guidelines

Create scenarios that test **framework capabilities**, not model intelligence:

- **Minimum 10 scenarios** per pattern
- **Diverse use cases** - Cover different real-world applications
- **Focus on framework features**:
  - Tool calling and result handling
  - Multi-step execution
  - State management
  - Error recovery
  - Conversation flow
- **Avoid**:
  - Testing general knowledge (model capability)
  - Complex reasoning without tool use
  - Scenarios that depend on training data

Example good scenarios:
- "Search for X and calculate Y based on results" (tests tool chaining)
- "Look up A, then look up B, compare them" (tests multi-step)
- "Process this list item by item" (tests iteration)

Example bad scenarios:
- "Explain quantum physics" (tests model knowledge, not framework)
- "Write a poem about X" (no tool use needed)

## Creating a New Pattern

When creating a new pattern, follow these steps:

1. Create the pattern directory:
   ```bash
   mkdir -p patterns/{pattern-name}/{langchain,autogen,openai}
   ```

2. **Start with evals** - Create `scenarios.yaml` first with 10+ test cases

3. Create required files:
   - `patterns/{pattern-name}/README.md` - Explain the pattern
   - `patterns/{pattern-name}/scenarios.yaml` - Test scenarios (create first!)
   - `patterns/{pattern-name}/tools.py` - Shared tools for all implementations
   - `patterns/{pattern-name}/prompts.py` - Shared prompts for all implementations
   - `patterns/{pattern-name}/run_evals.py` - Evaluation script
   - `patterns/{pattern-name}/{framework}/agent.py` - Implementation

4. Each `agent.py` must implement `BaseAgent` from `shared/base.py`:
   ```python
   from shared.base import BaseAgent, AgentResult

   class MyPatternAgent(BaseAgent):
       def _run(self, task: str) -> AgentResult:
           # Implementation here
           return AgentResult(
               output="result",
               steps=[...],
               metadata={"tokens": 100, "latency_ms": 500}
           )
   ```

## Adding a New Framework

When adding a new framework:

1. Add implementation folders to each pattern:
   ```bash
   for pattern in patterns/*/; do
       mkdir -p "$pattern/{new-framework}"
   done
   ```

2. Create a Claude skill in `.claude/skills/{framework}-expert/SKILL.md`

3. Add tracing setup function in `shared/tracing.py`

4. Update `requirements.txt` with framework dependencies

## Agent Interface

All agents must inherit from `BaseAgent` and implement `_run()`:

```python
from dataclasses import dataclass, field
from abc import ABC, abstractmethod

@dataclass
class AgentResult:
    output: str                              # Final answer
    steps: list[dict] = field(default_factory=list)  # Intermediate steps
    metadata: dict = field(default_factory=dict)     # Token count, timing, etc.
    # Optional extensions
    retrieved_docs: list[str] | None = None  # RAG pattern
    conversation: list[dict] | None = None   # Multi-agent pattern
    approval_requests: list[str] | None = None  # Human-in-the-loop

class BaseAgent(ABC):
    @abstractmethod
    def _run(self, task: str) -> AgentResult:
        pass
```

## Tracing with Langfuse

Tracing is optional and enabled via environment variables:
- `LANGFUSE_PUBLIC_KEY`
- `LANGFUSE_SECRET_KEY`
- `LANGFUSE_HOST` (optional)

Use framework-specific setup functions from `shared/tracing.py`:

```python
# LangChain
from shared.tracing import setup_langchain_tracing
handler = setup_langchain_tracing()  # Pass to callbacks

# AutoGen
from shared.tracing import setup_autogen_tracing
setup_autogen_tracing()  # Auto-instruments

# OpenAI
from shared.tracing import setup_openai_tracing
client = setup_openai_tracing()  # Returns traced client
```

## LLM Configuration

LLM is configured via environment variables (OpenAI-compatible API):
- `OPENAI_API_KEY` - API key
- `OPENAI_API_BASE` - Base URL (optional, for compatible providers)
- `MODEL_NAME` - Model to use (default: gpt-4)

## Running Evaluations

```bash
# Run evals for a specific pattern
cd patterns/react
python run_evals.py

# Run specific framework
python run_evals.py --framework langchain
```

## Scenarios Format

`scenarios.yaml` structure:
```yaml
scenarios:
  - name: "basic_task"
    description: "Simple task to test basic functionality"
    task: "What is 2 + 2?"
    expected_contains: ["4"]
    max_steps: 5

  - name: "complex_task"
    description: "Multi-step reasoning task"
    task: "Research and summarize..."
    expected_contains: ["summary", "conclusion"]
    max_steps: 10
```

## Code Style

- Python 3.11+
- Use type hints
- Explain steps in comments
- Follow existing patterns in the codebase
- Keep implementations focused - no over-engineering

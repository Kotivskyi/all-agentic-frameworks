# All Agentic Architectures

A comprehensive collection of agentic AI patterns implemented across multiple frameworks. Each pattern is implemented using LangChain, AutoGen, and OpenAI Assistants API, with standardized evaluations to compare approaches.

## Patterns

| Pattern | Description | Status |
|---------|-------------|--------|
| [ReAct](patterns/react/) | Reasoning + Acting loop - agent thinks then acts iteratively | In Progress |
| [Plan-and-Execute](patterns/plan-and-execute/) | Creates plan upfront, then executes steps | Planned |
| [Reflection](patterns/reflection/) | Agent reviews and critiques its own output | Planned |
| [Tool Use](patterns/tool-use/) | Function calling and tool integration | Planned |
| [Multi-Agent](patterns/multi-agent/) | Multiple specialized agents coordinating | Planned |
| [Hierarchical](patterns/hierarchical/) | Manager agent delegates to worker agents | Planned |
| [RAG](patterns/rag/) | Retrieval-augmented generation with vector search | Planned |
| [Human-in-the-Loop](patterns/human-in-the-loop/) | Checkpoints requiring human approval | Planned |

## Frameworks

- **LangChain/LangGraph** - Flexible chain composition and graph-based agent workflows
- **AutoGen** - Microsoft's framework for multi-agent conversations
- **OpenAI SDK** - Direct OpenAI API with function calling

## Quick Start

### Prerequisites

- Python 3.11+
- [uv](https://github.com/astral-sh/uv) package manager

### Installation

```bash
# Clone the repository
git clone https://github.com/Kotivskyi/all-agentic-frameworks.git
cd all-agentic-frameworks

# Create and activate virtual environment
uv venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate

# Install dependencies
uv pip install -r requirements.txt

# Set up environment variables
cp .env.example .env
# Edit .env with your API keys
```

### Configuration

#### Recommended: Free Models via OpenRouter

[OpenRouter](https://openrouter.ai) provides access to many free models through an OpenAI-compatible API.

1. Create an account at [openrouter.ai](https://openrouter.ai)
2. Get your API key from [openrouter.ai/keys](https://openrouter.ai/keys)
3. Configure privacy settings at [openrouter.ai/settings/privacy](https://openrouter.ai/settings/privacy) (required for free models)

Create a `.env` file:

```bash
OPENAI_API_KEY=sk-or-v1-your-openrouter-key
OPENAI_API_BASE=https://openrouter.ai/api/v1
MODEL_NAME=kwaipilot/kat-coder-pro:free
```

#### Free Model Comparison

We tested several free models on OpenRouter for ReAct pattern performance:

| Model | Pass Rate | Consistency | Recommendation |
|-------|-----------|-------------|----------------|
| `kwaipilot/kat-coder-pro:free` | 9-10/10 | Very stable | Best choice |
| `google/gemma-3-27b-it:free` | 7/10 | Stable | Good alternative |
| `meta-llama/llama-3.3-70b-instruct:free` | 4-5/10 | Variable | Not recommended |
| `qwen/qwen3-coder:free` | 1-4/10 | Highly variable | Not recommended |

#### Alternative: Direct OpenAI API

```bash
OPENAI_API_KEY=sk-your-openai-key
OPENAI_API_BASE=https://api.openai.com/v1
MODEL_NAME=gpt-4
```

#### Optional: Enable Langfuse Tracing

```bash
LANGFUSE_PUBLIC_KEY=pk-...
LANGFUSE_SECRET_KEY=sk-...
LANGFUSE_HOST=https://cloud.langfuse.com
```

### Running an Example

```bash
# Run ReAct pattern with LangChain
cd patterns/react/langchain
python agent.py "What is the capital of France?"

# Run evaluations for a pattern
cd patterns/react
python run_evals.py
```

## Project Structure

```
all-agentic-architectures/
├── shared/                    # Common utilities
│   ├── config.py              # LLM configuration
│   ├── base.py                # BaseAgent, AgentResult
│   ├── tracing.py             # Langfuse integration
│   └── eval_utils.py          # Evaluation helpers
├── patterns/
│   └── {pattern}/
│       ├── README.md          # Pattern explanation
│       ├── run_evals.py       # Evaluation runner
│       ├── scenarios.yaml     # Test scenarios
│       ├── langchain/         # LangChain implementation
│       ├── autogen/           # AutoGen implementation
│       └── openai/            # OpenAI SDK implementation
└── .claude/skills/            # Claude Code skills for each framework
```

## Evaluations

Each pattern includes:
- **Scenario-based tests** - Predefined tasks with expected outcomes
- **Metrics** - Token usage, latency, step count, success rate

Run evaluations:

```bash
# All frameworks for a pattern
python patterns/react/run_evals.py

# Specific framework
python patterns/react/run_evals.py --framework langchain

# All patterns (from root)
for pattern in patterns/*/; do python "$pattern/run_evals.py"; done
```

## Adding New Patterns

See [CLAUDE.md](CLAUDE.md) for detailed instructions on adding new patterns or frameworks.

## Tracing with Langfuse

Set Langfuse environment variables to enable automatic tracing:
- View traces at [cloud.langfuse.com](https://cloud.langfuse.com)
- Compare performance across frameworks
- Debug agent behavior step-by-step

## Contributing

1. Fork the repository
2. Create a feature branch
3. Implement your changes following the existing patterns
4. Run evaluations to ensure everything works
5. Submit a pull request

## License

MIT

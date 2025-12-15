# Implementation Plan

This document tracks the implementation progress and next steps for the all-agentic-architectures project.

## Project Overview

A repository demonstrating 8 agentic AI patterns implemented across 3 frameworks (LangChain, AutoGen, OpenAI Assistants), with standardized evaluations.

## Completed

### Infrastructure (Done)
- [x] Directory structure for all patterns and frameworks
- [x] `CLAUDE.md` - Instructions for Claude Code
- [x] `README.md` - Project overview and quick start
- [x] `requirements.txt` - Python dependencies
- [x] `.env.example` - Environment variable template
- [x] `.gitignore` - Git ignore rules

### Shared Module (Done)
- [x] `shared/__init__.py` - Package exports
- [x] `shared/base.py` - BaseAgent and AgentResult classes
- [x] `shared/config.py` - LLM configuration utilities
- [x] `shared/tracing.py` - Langfuse setup for each framework
- [x] `shared/eval_utils.py` - Evaluation utilities and metrics

### Claude Skills (Done)
- [x] `.claude/skills/langchain-expert/SKILL.md`
- [x] `.claude/skills/autogen-expert/SKILL.md`
- [x] `.claude/skills/openai-assistants-expert/SKILL.md`

### Pattern Documentation (Done)
- [x] `patterns/react/README.md`
- [x] `patterns/plan-and-execute/README.md`
- [x] `patterns/reflection/README.md`
- [x] `patterns/tool-use/README.md`
- [x] `patterns/multi-agent/README.md`
- [x] `patterns/hierarchical/README.md`
- [x] `patterns/rag/README.md`
- [x] `patterns/human-in-the-loop/README.md`

### Template Files (Done - ReAct pattern)
- [x] `patterns/react/scenarios.yaml` - Test scenarios
- [x] `patterns/react/run_evals.py` - Evaluation runner
- [x] `patterns/react/langchain/agent.py` - Stub
- [x] `patterns/react/autogen/agent.py` - Stub
- [x] `patterns/react/openai/agent.py` - Stub

## Next Steps

### Phase 1: Implement ReAct Pattern (Recommended First)
1. **LangChain ReAct Agent**
   - Use `create_react_agent` from langchain.agents
   - Add search and calculator tools
   - Implement proper step tracking
   - Test with scenarios.yaml

2. **AutoGen ReAct Agent**
   - Create AssistantAgent with ReAct system prompt
   - Register tools as functions
   - Parse thought/action/observation from responses
   - Capture conversation as steps

3. **OpenAI SDK ReAct Agent**
   - Use chat completions with function calling
   - Implement agent loop with tool execution
   - Parse tool calls and send results back
   - Track steps from tool call history

4. **Validate Evaluations**
   - Run `python patterns/react/run_evals.py`
   - Compare metrics across frameworks
   - Adjust scenarios if needed

### Phase 1.5: Reflect and Improve Architecture

After ReAct is working, review and fix issues before scaling:

1. **Review shared module**
   - Is `BaseAgent` interface sufficient?
   - Is `AgentResult` capturing all needed data?
   - Are tracing utilities working correctly?

2. **Review tool/prompt abstractions**
   - Is `tools.py` structure reusable for other patterns?
   - Is `prompts.py` flexible enough?
   - Are framework-specific wrappers clean?

3. **Review eval utilities**
   - Is `scenarios.yaml` format sufficient?
   - Are metrics being captured correctly?
   - Is the reporting useful?

4. **Identify pain points**
   - What was awkward during implementation?
   - What would make the next pattern easier?
   - Any code duplication to eliminate?

5. **Refactor as needed** before proceeding

### Phase 2: Complete Remaining Patterns
For each pattern, copy the template structure from ReAct:

```bash
# Copy template to new pattern
cp patterns/react/scenarios.yaml patterns/{pattern}/
cp patterns/react/run_evals.py patterns/{pattern}/
# Update imports and class names in run_evals.py
```

**Order suggestion** (simplest to most complex):
1. Tool Use - Similar to ReAct but simpler
2. Reflection - Two-phase generation
3. Plan-and-Execute - Planning then execution
4. RAG - Requires vector store setup
5. Multi-Agent - Multiple coordinating agents
6. Hierarchical - Manager-worker structure
7. Human-in-the-Loop - Requires interaction handling

### Phase 3: Enhancements
- [ ] Add more evaluation scenarios per pattern
- [ ] Implement comparison reporting (HTML/markdown output)
- [ ] Add cost tracking (token usage * price)
- [ ] Create example notebooks for each pattern
- [ ] Add CI/CD for running evaluations

## Quick Commands

```bash
# Install dependencies
uv pip install -r requirements.txt

# Set up environment
cp .env.example .env
# Edit .env with your API keys

# Run ReAct evaluations (once implemented)
cd patterns/react
python run_evals.py

# Run specific framework
python run_evals.py --framework langchain
```

## Implementation Tips

### Starting a New Pattern Implementation
1. Read the pattern's README.md for context
2. Check the relevant Claude skill in `.claude/skills/`
3. Start with LangChain (usually most straightforward)
4. Copy working logic to other frameworks
5. Run evaluations to compare

### Adding New Tools
Tools should be consistent across frameworks. Define in shared if used by multiple patterns:

```python
# shared/tools.py (if needed)
def search(query: str) -> str:
    """Search the web for information."""
    # Implementation
    pass

def calculator(expression: str) -> str:
    """Evaluate a mathematical expression."""
    # Implementation
    pass
```

### Debugging
- Enable Langfuse tracing by setting env vars
- Use `verbose=True` in LangChain
- Check AutoGen conversation history
- Review OpenAI run steps

## Questions for Future Sessions

When continuing implementation, consider:
1. What specific tools should each pattern have?
2. Should tools be shared across patterns or pattern-specific?
3. How detailed should step tracking be?
4. What additional metrics are valuable?

"""LangChain implementation of the ReAct pattern."""

# TODO: Implement ReAct agent using LangChain
# See .claude/skills/langchain-expert/SKILL.md for guidance

from shared.base import BaseAgent, AgentResult


class ReactAgent(BaseAgent):
    """ReAct agent using LangChain."""

    def __init__(self):
        # TODO: Initialize LLM, tools, and agent
        pass

    def _run(self, task: str) -> AgentResult:
        # TODO: Implement ReAct loop
        raise NotImplementedError("LangChain ReAct agent not yet implemented")

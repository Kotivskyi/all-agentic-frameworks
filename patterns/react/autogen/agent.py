"""AutoGen implementation of the ReAct pattern."""

# TODO: Implement ReAct agent using AutoGen
# See .claude/skills/autogen-expert/SKILL.md for guidance

from shared.base import BaseAgent, AgentResult


class ReactAgent(BaseAgent):
    """ReAct agent using AutoGen."""

    def __init__(self):
        # TODO: Initialize agents and configuration
        pass

    def _run(self, task: str) -> AgentResult:
        # TODO: Implement ReAct loop
        raise NotImplementedError("AutoGen ReAct agent not yet implemented")

"""Base classes for agent implementations."""

from abc import ABC, abstractmethod
from dataclasses import dataclass, field


@dataclass
class AgentResult:
    """Standardized result from agent execution.

    Attributes:
        output: Final answer/response from the agent
        steps: List of intermediate steps (thoughts, actions, observations)
        metadata: Execution metadata (tokens, latency, etc.)
        retrieved_docs: Documents retrieved (RAG pattern)
        conversation: Conversation history (multi-agent pattern)
        approval_requests: Actions requiring approval (human-in-the-loop)
    """
    output: str
    steps: list[dict] = field(default_factory=list)
    metadata: dict = field(default_factory=dict)

    # Optional extension fields for specific patterns
    retrieved_docs: list[str] | None = None
    conversation: list[dict] | None = None
    approval_requests: list[str] | None = None


class BaseAgent(ABC):
    """Base class for all agent implementations.

    All agents must inherit from this class and implement the _run method.
    The run method provides common functionality like tracing.

    Example:
        class MyAgent(BaseAgent):
            def _run(self, task: str) -> AgentResult:
                # Implementation here
                return AgentResult(output="result")

        agent = MyAgent()
        result = agent.run("Do something")
    """

    def run(self, task: str) -> AgentResult:
        """Execute the agent on a task.

        Args:
            task: The task description/prompt for the agent

        Returns:
            AgentResult with the output and execution details
        """
        return self._run(task)

    @abstractmethod
    def _run(self, task: str) -> AgentResult:
        """Internal implementation of agent execution.

        Subclasses must implement this method.

        Args:
            task: The task description/prompt for the agent

        Returns:
            AgentResult with the output and execution details
        """
        pass

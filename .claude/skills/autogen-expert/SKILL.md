---
name: autogen-expert
description: Expert guidance on Microsoft AutoGen multi-agent systems. Covers agent configuration, group chat management, conversation patterns, speaker selection, and code execution. Use when implementing AutoGen agents, setting up multi-agent conversations, or debugging agent interactions.
---

# AutoGen Expert

## Instructions

When helping with AutoGen implementations in this repo:

1. Follow the `BaseAgent` interface from `shared/base.py`
2. Use `setup_autogen_tracing()` from `shared/tracing.py` for Langfuse integration
3. Use `get_llm_config()` from `shared/config.py` for LLM settings
4. Return `AgentResult` with output, steps, and metadata

## Core Components

### Agent Types
- **AssistantAgent**: AI-powered agent for tasks
- **UserProxyAgent**: Represents human or executes code
- **GroupChatManager**: Orchestrates multi-agent conversations

### LLM Configuration
```python
from shared.config import get_llm_config

config = get_llm_config()
llm_config = {
    "config_list": [{
        "model": config.model_name,
        "api_key": config.api_key,
        "base_url": config.api_base,
    }]
}
```

### Basic Two-Agent Setup
```python
from autogen import AssistantAgent, UserProxyAgent

assistant = AssistantAgent(
    name="assistant",
    llm_config=llm_config,
    system_message="You are a helpful assistant."
)

user_proxy = UserProxyAgent(
    name="user_proxy",
    human_input_mode="NEVER",
    code_execution_config={"use_docker": False}
)

user_proxy.initiate_chat(assistant, message=task)
```

### Multi-Agent Group Chat
```python
from autogen import GroupChat, GroupChatManager

researcher = AssistantAgent("researcher", llm_config=llm_config)
coder = AssistantAgent("coder", llm_config=llm_config)
reviewer = AssistantAgent("reviewer", llm_config=llm_config)

group_chat = GroupChat(
    agents=[user_proxy, researcher, coder, reviewer],
    messages=[],
    max_round=10,
    speaker_selection_method="auto"  # or "round_robin", "random", custom function
)

manager = GroupChatManager(groupchat=group_chat, llm_config=llm_config)
user_proxy.initiate_chat(manager, message=task)
```

### Speaker Selection Methods
- `"auto"`: LLM decides next speaker
- `"round_robin"`: Sequential turn-taking
- `"random"`: Random selection
- Custom function: `def custom_selector(last_speaker, groupchat) -> Agent`

### Function Calling
```python
@assistant.register_for_llm(description="Search the web")
def search(query: str) -> str:
    return "search results..."

@user_proxy.register_for_execution()
def search(query: str) -> str:
    return "search results..."
```

## Tracing Setup
```python
from shared.tracing import setup_autogen_tracing

# Call once at start - auto-instruments all AutoGen calls
setup_autogen_tracing()
```

## Implementation Template

```python
from shared.base import BaseAgent, AgentResult
from shared.config import get_llm_config
from shared.tracing import setup_autogen_tracing
from autogen import AssistantAgent, UserProxyAgent

class AutoGenAgent(BaseAgent):
    def __init__(self):
        setup_autogen_tracing()

        config = get_llm_config()
        self.llm_config = {
            "config_list": [{
                "model": config.model_name,
                "api_key": config.api_key,
                "base_url": config.api_base,
            }]
        }

    def _run(self, task: str) -> AgentResult:
        assistant = AssistantAgent("assistant", llm_config=self.llm_config)
        user_proxy = UserProxyAgent(
            "user",
            human_input_mode="NEVER",
            code_execution_config=False
        )

        chat_result = user_proxy.initiate_chat(assistant, message=task)

        return AgentResult(
            output=chat_result.summary,
            steps=[{"role": m["role"], "content": m["content"]} for m in chat_result.chat_history],
            conversation=chat_result.chat_history,
            metadata={"messages": len(chat_result.chat_history)}
        )
```

## Common Patterns

### Termination Conditions
```python
def is_termination_msg(msg):
    return "TERMINATE" in msg.get("content", "")

assistant = AssistantAgent(
    "assistant",
    llm_config=llm_config,
    is_termination_msg=is_termination_msg
)
```

### Nested Chats
```python
assistant.register_nested_chats(
    [{"recipient": specialist, "message": "Help with this subtask"}],
    trigger=lambda sender: "need specialist" in sender.last_message()
)
```

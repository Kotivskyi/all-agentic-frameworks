---
name: langchain-expert
description: Expert guidance on LangChain and LangGraph. Covers chain composition, memory management, agents (ReAct, tool-using), RAG systems, callbacks, and prompt optimization. Use when implementing LangChain agents, building chains, or working with LangGraph workflows.
---

# LangChain Expert

## Instructions

When helping with LangChain implementations in this repo:

1. Follow the `BaseAgent` interface from `shared/base.py`
2. Use `setup_langchain_tracing()` from `shared/tracing.py` for Langfuse integration
3. Use `get_llm_config()` from `shared/config.py` for LLM settings
4. Return `AgentResult` with output, steps, and metadata

## Key Patterns

### Chain Composition
- Use LCEL (LangChain Expression Language) for modern chains
- Pipe operators: `prompt | llm | parser`
- RunnablePassthrough for data flow

### Agent Setup
```python
from langchain.agents import create_react_agent, AgentExecutor
from langchain_openai import ChatOpenAI
from langchain.tools import Tool

llm = ChatOpenAI(model="gpt-4")
tools = [Tool(name="...", func=..., description="...")]
agent = create_react_agent(llm, tools, prompt)
executor = AgentExecutor(agent=agent, tools=tools, verbose=True)
```

### Memory
- ConversationBufferMemory for short conversations
- ConversationSummaryMemory for long conversations
- Use memory in chains via `memory` parameter

### Callbacks for Tracing
```python
from shared.tracing import setup_langchain_tracing

handler = setup_langchain_tracing()
result = executor.invoke(
    {"input": task},
    config={"callbacks": [handler]} if handler else {}
)
```

### RAG Pattern
```python
from langchain_community.vectorstores import FAISS
from langchain_openai import OpenAIEmbeddings
from langchain.chains import RetrievalQA

embeddings = OpenAIEmbeddings()
vectorstore = FAISS.from_documents(docs, embeddings)
retriever = vectorstore.as_retriever()
qa_chain = RetrievalQA.from_chain_type(llm, retriever=retriever)
```

## LangGraph for Complex Workflows

```python
from langgraph.graph import StateGraph, END
from typing import TypedDict

class AgentState(TypedDict):
    messages: list
    next_step: str

graph = StateGraph(AgentState)
graph.add_node("agent", agent_node)
graph.add_node("tools", tool_node)
graph.add_edge("agent", "tools")
graph.add_conditional_edges("tools", should_continue, {"continue": "agent", "end": END})

app = graph.compile()
```

## Implementation Template

```python
from shared.base import BaseAgent, AgentResult
from shared.config import get_llm_config
from shared.tracing import setup_langchain_tracing
from langchain_openai import ChatOpenAI

class LangChainAgent(BaseAgent):
    def __init__(self):
        config = get_llm_config()
        self.llm = ChatOpenAI(
            model=config.model_name,
            api_key=config.api_key,
            base_url=config.api_base,
        )
        self.handler = setup_langchain_tracing()

    def _run(self, task: str) -> AgentResult:
        callbacks = [self.handler] if self.handler else []
        # Implementation here
        return AgentResult(
            output="result",
            steps=[{"thought": "...", "action": "..."}],
            metadata={"tokens": 100}
        )
```

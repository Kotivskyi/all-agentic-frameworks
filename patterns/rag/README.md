# RAG Pattern

**Retrieval-Augmented Generation** - The agent retrieves relevant documents before generating a response.

## How It Works

1. **Indexing**: Documents are chunked and embedded into a vector store
2. **Query**: User question is embedded
3. **Retrieval**: Most similar document chunks are retrieved
4. **Augmentation**: Retrieved context is added to the prompt
5. **Generation**: LLM generates response using the context

## When to Use

- Q&A over private documents
- Knowledge bases and documentation
- Any task requiring specific factual knowledge
- Reducing hallucinations by grounding in sources

## Example Flow

```
Task: "What is our company's vacation policy?"

Retrieval:
Query embedding: [0.1, 0.3, ...]
Top 3 chunks:
1. "Employees receive 15 days PTO annually..." (similarity: 0.92)
2. "Vacation requests must be submitted 2 weeks..." (similarity: 0.87)
3. "Unused PTO can be carried over up to 5 days..." (similarity: 0.84)

Augmented Prompt:
Context: [Retrieved chunks]
Question: What is our company's vacation policy?

Response: Based on our company policy, employees receive 15 days of PTO
annually. Vacation requests should be submitted 2 weeks in advance, and
up to 5 unused days can be carried over to the next year.
```

## Implementations

| Framework | Status | Notes |
|-----------|--------|-------|
| LangChain | Planned | RetrievalQA or LCEL with retriever |
| AutoGen | Planned | RAG agent with retrieval function |
| OpenAI SDK | Planned | File search tool |

## Key Considerations

- **Chunking strategy**: How to split documents
- **Embedding model**: Quality of semantic similarity
- **Top-k selection**: How many chunks to retrieve
- **Context window**: Don't exceed token limits
- **Source attribution**: Show where answers come from

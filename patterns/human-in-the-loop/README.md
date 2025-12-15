# Human-in-the-Loop Pattern

**Checkpoints for Human Approval** - The agent pauses at critical points to request human input or approval.

## How It Works

1. **Execution**: Agent works on the task
2. **Checkpoint**: Agent reaches a decision requiring human input
3. **Request**: Agent presents options or asks for approval
4. **Human Input**: User provides direction or approval
5. **Continue**: Agent proceeds based on human input

## When to Use

- High-stakes decisions requiring human judgment
- Actions with irreversible consequences
- Tasks where user preferences matter
- Compliance requirements for human oversight

## Example Flow

```
Task: "Draft and send quarterly report email to stakeholders"

[Agent] Drafting email...

--- CHECKPOINT: Review Draft ---
Subject: Q4 2024 Results Summary
Body: [Draft content]

Approve this draft? [Yes / Edit / Cancel]

[Human] Edit - Please add the revenue growth percentage

[Agent] Updating draft with revenue growth...

--- CHECKPOINT: Confirm Send ---
Ready to send to 50 stakeholders.
Proceed? [Yes / Cancel]

[Human] Yes

[Agent] Email sent successfully.
```

## Implementations

| Framework | Status | Notes |
|-----------|--------|-------|
| LangChain | Planned | Interrupt nodes in LangGraph |
| AutoGen | Planned | UserProxyAgent with ALWAYS input mode |
| OpenAI SDK | Planned | Run status checks with user prompts |

## Key Considerations

- **Checkpoint placement**: Where to pause for input
- **Information presentation**: Give humans enough context
- **Timeout handling**: What if human doesn't respond?
- **Approval levels**: Different checkpoints for different risks
- **Audit trail**: Log all human decisions

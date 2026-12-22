# Example 2: LangGraph AgentCore Checkpointing

This example uses LangChain `create_agent`, Groq, and
`AgentCoreMemorySaver`. The checkpointer maps `thread_id` to AgentCore session
and `actor_id` to AgentCore actor.

Run:

```bash
uv run python examples/02_agent_checkpointing/main.py
```

The memory resource is retained after normal shutdown. Delete it explicitly:

```python
checkpoint_service.delete_memory(memory_id)
```

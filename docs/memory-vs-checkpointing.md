# Mem0 Memory vs AgentCore Checkpointing

| Area | Mem0 | LangGraph + AgentCore |
|---|---|---|
| Purpose | Retrieved semantic facts | Full conversation/checkpoint state |
| Scope | User or application | Thread and actor |
| Storage | Local FAISS in this project | AgentCore Memory |
| Recall | Search relevant memories | Rehydrate prior graph state |
| Isolation | Bound user ID | Separate thread and actor |
| LLM | Groq | Groq |

Use Mem0 for preferences and durable knowledge. Use checkpoints for stateful
conversations that must resume or inspect history.

# Short-Term Memory with LangGraph Checkpoints

`AgentCoreMemorySaver` persists LangGraph state in Amazon Bedrock AgentCore
Memory. `thread_id` maps to AgentCore `session_id`; `actor_id` identifies the
user or agent.

The math agent uses `create_agent` and Groq but never uses a Bedrock model.
The memory resource is persistent and must be deleted with the explicit cleanup
operation when no longer needed.

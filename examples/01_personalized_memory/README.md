# Example 1: Personalized Mem0 Memory

This example demonstrates per-user long-term memory with Mem0, FastEmbed, FAISS,
Strands Agents, Groq, and DuckDuckGo search.

The user ID is normalized and bound in application code. The agent never chooses
another user's memory store. Cross-user access exists only in the separate
`AdministratorMemoryAgent`.

Run:

```bash
uv run python examples/01_personalized_memory/main.py
```

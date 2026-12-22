# Architecture

```mermaid
flowchart LR
  A[Example entry point] --> B[Reusable service]
  B --> C[Groq provider]
  B --> D[Mem0 or AgentCore]
  D --> E[Local FAISS or AWS]
```

Configuration is centralized in `Settings`. External integrations live outside
the core orchestration classes, and examples delegate to reusable services.

# Long-Term Memory with Mem0

Mem0 extracts facts, creates embeddings, and searches stored memories. This
project uses local FastEmbed embeddings and FAISS-backed local storage.

The security boundary is application code: `normalize_user_id()` creates a
Mem0 user ID, and `PersonalizedMemoryAgent` binds that ID to `Mem0MemoryTool`.
Prompt text is guidance only. The separate administrator agent owns the
explicit cross-user read capability.

Local FAISS storage is suitable for learning and local demonstrations, not
distributed production workloads.

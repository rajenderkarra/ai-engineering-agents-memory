"""Mem0 operations bound to an application-selected user ID."""

from typing import Any


class Mem0Service:
    """Reusable wrapper around the Strands Mem0 service client."""

    def __init__(self, user_id: str, config: dict[str, Any]) -> None:
        if not user_id:
            raise ValueError("A user ID is required.")
        self.user_id = user_id
        self.config = config
        try:
            from strands_tools.mem0_memory import Mem0ServiceClient
        except ImportError as exc:
            raise RuntimeError(
                "strands-agents-tools[mem0-memory] is required."
            ) from exc
        self._client = Mem0ServiceClient(config=config)

    def add(self, content: str) -> Any:
        return self._client.store_memory(content, user_id=self.user_id)

    def search(self, query: str) -> Any:
        return self._client.search_memories(query=query, user_id=self.user_id)

    def list_memories(self) -> Any:
        return self._client.list_memories(user_id=self.user_id)

    def delete(self, memory_id: str) -> Any:
        delete = getattr(self._client, "delete_memory", None)
        if delete is None:
            raise NotImplementedError(
                "The installed Mem0 client does not expose delete."
            )
        return delete(memory_id)

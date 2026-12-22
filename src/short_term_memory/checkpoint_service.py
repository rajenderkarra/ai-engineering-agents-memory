"""AgentCore Memory resource and LangGraph checkpointer management."""

from typing import Any, cast

from config.settings import Settings


class AgentCoreCheckpointService:
    def __init__(
        self,
        settings: Settings,
        *,
        memory_name: str = "MathLanggraphAgentGroq",
        memory_client: Any | None = None,
    ) -> None:
        settings.require_groq()
        self.settings = settings
        self.memory_name = memory_name
        self._memory_client = memory_client

    def _client(self) -> Any:
        if self._memory_client is not None:
            return self._memory_client
        try:
            from bedrock_agentcore.memory import MemoryClient
        except ImportError as exc:
            raise RuntimeError(
                "bedrock-agentcore is required for checkpointing."
            ) from exc
        self._memory_client = MemoryClient(region_name=self.settings.aws_region)
        return self._memory_client

    def create_or_get_memory(self) -> dict[str, Any]:
        client = self._client()
        memory = client.create_or_get_memory(
            name=self.memory_name,
            description="Short-term memory for the LangGraph math agent",
        )
        if "id" not in memory:
            raise RuntimeError("AgentCore did not return a memory resource ID.")
        return cast(dict[str, Any], memory)

    def create_checkpointer(self, memory_id: str) -> Any:
        try:
            from langgraph_checkpoint_aws import AgentCoreMemorySaver
        except ImportError as exc:
            raise RuntimeError("langgraph-checkpoint-aws is required.") from exc
        return AgentCoreMemorySaver(memory_id, region_name=self.settings.aws_region)

    def delete_memory(self, memory_id: str) -> None:
        self._client().delete_memory_and_wait(
            memory_id=memory_id,
            max_wait=300,
            poll_interval=10,
        )

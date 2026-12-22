"""Session identifiers for LangGraph and AgentCore."""

from dataclasses import dataclass


@dataclass(frozen=True, slots=True)
class SessionConfig:
    thread_id: str
    actor_id: str

    def __post_init__(self) -> None:
        for name, value in (("thread_id", self.thread_id), ("actor_id", self.actor_id)):
            if not value or not value.strip():
                raise ValueError(f"{name} must not be empty.")

    def langgraph_config(self) -> dict[str, dict[str, str]]:
        return {
            "configurable": {
                "thread_id": self.thread_id,
                "actor_id": self.actor_id,
            }
        }

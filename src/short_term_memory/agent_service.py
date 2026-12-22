"""LangGraph math agent orchestration."""

from typing import Any, cast

from langchain.agents import create_agent

from config.settings import Settings
from providers.groq import create_chat_model
from short_term_memory.checkpoint_service import (
    AgentCoreCheckpointService,
)
from tools.math_tools import add, multiply


class MathAgentService:
    def __init__(
        self,
        settings: Settings,
        checkpoint_service: AgentCoreCheckpointService,
        memory_id: str,
    ) -> None:
        self.settings = settings
        self.checkpoint_service = checkpoint_service
        self.memory_id = memory_id
        self.checkpointer = checkpoint_service.create_checkpointer(memory_id)
        self.model = create_chat_model(settings, max_retries=5)
        self.agent = create_agent(
            model=self.model,
            tools=[add, multiply],
            system_prompt=(
                "You are a helpful assistant. Use the tools for every calculation."
            ),
            checkpointer=self.checkpointer,
        )

    def invoke(self, message: str, config: Any) -> Any:
        return self.agent.invoke(
            {"messages": [{"role": "user", "content": message}]},
            config=config,
        )

    def stream(
        self,
        message: str,
        config: Any,
        stream_mode: str = "updates",
    ) -> Any:
        dynamic_agent = cast(Any, self.agent)
        return dynamic_agent.stream(
            {"messages": [{"role": "user", "content": message}]},
            stream_mode=stream_mode,
            config=config,
        )

    def get_state(self, config: Any) -> Any:
        return self.agent.get_state(config)

    def get_history(self, config: Any) -> Any:
        return self.agent.get_state_history(config)

"""Runnable LangGraph AgentCore checkpoint demonstration."""

from config.settings import Settings
from short_term_memory.agent_service import (
    MathAgentService,
)
from short_term_memory.checkpoint_service import (
    AgentCoreCheckpointService,
)
from short_term_memory.session import SessionConfig
from utils.logging import configure_logging


def main() -> None:
    configure_logging()
    settings = Settings.from_env()
    settings.require_groq()

    checkpoint_service = AgentCoreCheckpointService(settings)
    memory = checkpoint_service.create_or_get_memory()
    memory_id = memory["id"]
    agent = MathAgentService(settings, checkpoint_service, memory_id)

    session = SessionConfig(thread_id="session-1", actor_id="react-agent-1")
    config = session.langgraph_config()
    print(
        agent.invoke(
            "What is 1337 times 515321? Then add 412 and return the value.",
            config,
        )
    )

    print("Saved state:")
    state = agent.get_state(config)
    for message in state.values.get("messages", []):
        print(f"{message.type}: {message.text}")

    print("Checkpoint history:")
    for checkpoint in agent.get_history(config):
        checkpoint_id = checkpoint.config["configurable"]["checkpoint_id"]
        print(f"Checkpoint {checkpoint_id}")

    continuation = agent.invoke(
        "What were the first calculations I asked you to do?",
        config,
    )
    print(continuation)

    new_session = SessionConfig(thread_id="session-2", actor_id="react-agent-1")
    print(
        agent.invoke(
            "What values did I ask you to multiply and add?",
            new_session.langgraph_config(),
        )
    )

    print(
        "The memory resource is intentionally retained. "
        f"Call cleanup_memory('{memory_id}') explicitly to delete it."
    )


if __name__ == "__main__":
    main()

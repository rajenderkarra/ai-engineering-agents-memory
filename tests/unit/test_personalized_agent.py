from unittest.mock import patch

from long_term_memory.agent import (
    PersonalizedMemoryAgent,
)


def test_personalized_agent_normalizes_and_binds_user(settings) -> None:
    agent = PersonalizedMemoryAgent(settings, "Mona Mona")

    assert agent.user_name == "Mona Mona"
    assert agent.user_id == "mona_mona"


@patch(
    "long_term_memory.agent.FastEmbedLangChainEmbeddings"
)
def test_mem0_config_uses_local_embeddings(mock_embeddings, settings) -> None:
    mock_embeddings.return_value = object()
    agent = PersonalizedMemoryAgent(settings, "Mona Mona")

    config = agent.build_mem0_config()

    assert config["embedder"]["provider"] == "langchain"

import pytest

from short_term_memory.session import SessionConfig


def test_session_config_maps_thread_and_actor() -> None:
    config = SessionConfig("session-1", "react-agent-1")
    assert config.langgraph_config() == {
        "configurable": {
            "thread_id": "session-1",
            "actor_id": "react-agent-1",
        }
    }


@pytest.mark.parametrize(
    ("thread_id", "actor_id"),
    [("", "actor"), ("session", ""), ("  ", "actor")],
)
def test_session_config_rejects_empty_ids(thread_id: str, actor_id: str) -> None:
    with pytest.raises(ValueError):
        SessionConfig(thread_id, actor_id)

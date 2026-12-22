from unittest.mock import MagicMock

import pytest

from short_term_memory.checkpoint_service import (
    AgentCoreCheckpointService,
)


def test_create_or_get_memory(settings) -> None:
    client = MagicMock()
    client.create_or_get_memory.return_value = {
        "id": "memory-123",
        "status": "ACTIVE",
    }
    service = AgentCoreCheckpointService(settings, memory_client=client)

    memory = service.create_or_get_memory()

    assert memory["id"] == "memory-123"
    client.create_or_get_memory.assert_called_once()


def test_create_memory_requires_returned_id(settings) -> None:
    client = MagicMock()
    client.create_or_get_memory.return_value = {"status": "ACTIVE"}
    service = AgentCoreCheckpointService(settings, memory_client=client)

    with pytest.raises(RuntimeError):
        service.create_or_get_memory()


def test_explicit_cleanup(settings) -> None:
    client = MagicMock()
    service = AgentCoreCheckpointService(settings, memory_client=client)

    service.delete_memory("memory-123")

    client.delete_memory_and_wait.assert_called_once_with(
        memory_id="memory-123",
        max_wait=300,
        poll_interval=10,
    )

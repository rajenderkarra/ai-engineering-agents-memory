from unittest.mock import MagicMock, patch

from long_term_memory.mem0_service import Mem0Service


@patch("strands_tools.mem0_memory.Mem0ServiceClient")
def test_mem0_operations_are_bound_to_user(mock_client_class) -> None:
    client = MagicMock()
    mock_client_class.return_value = client
    client.store_memory.return_value = {"id": "memory-1"}
    client.search_memories.return_value = {"results": []}
    client.list_memories.return_value = {"results": []}

    service = Mem0Service("mona_mona", {"embedder": {}})

    assert service.add("likes vegetables") == {"id": "memory-1"}
    assert service.search("food") == {"results": []}
    assert service.list_memories() == {"results": []}
    client.list_memories.assert_called_once_with(user_id="mona_mona")

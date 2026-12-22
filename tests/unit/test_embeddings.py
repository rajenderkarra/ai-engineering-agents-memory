from unittest.mock import patch

import numpy as np

from embeddings.local_embeddings import (
    FastEmbedLangChainEmbeddings,
)


@patch("fastembed.TextEmbedding")
def test_embedding_generation_and_dimension(mock_embedding, monkeypatch) -> None:
    mock_embedding.return_value.embed.return_value = iter(
        [np.ones(1024, dtype=np.float32)]
    )
    embeddings = FastEmbedLangChainEmbeddings()
    vector = embeddings.embed_query("hello")
    assert len(vector) == 1024


@patch("fastembed.TextEmbedding")
def test_embed_documents_empty_input(mock_embedding) -> None:
    embeddings = FastEmbedLangChainEmbeddings()
    assert embeddings.embed_documents([]) == []

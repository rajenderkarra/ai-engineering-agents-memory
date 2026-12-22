"""FastEmbed wrapper compatible with LangChain and Mem0."""

from langchain_core.embeddings import Embeddings


class FastEmbedLangChainEmbeddings(Embeddings):
    """1024-dimensional local embeddings used by the Mem0 FAISS example."""

    model_name = "mixedbread-ai/mxbai-embed-large-v1"

    def __init__(self, model_name: str = model_name) -> None:
        try:
            from fastembed import TextEmbedding
        except ImportError as exc:
            raise RuntimeError(
                "fastembed is required for local memory embeddings."
            ) from exc
        self.model = TextEmbedding(model_name)

    def embed_documents(self, texts: list[str]) -> list[list[float]]:
        if not texts:
            return []
        return [vector.tolist() for vector in self.model.embed(texts)]

    def embed_query(self, text: str) -> list[float]:
        vectors = self.embed_documents([text])
        if not vectors:
            raise RuntimeError("FastEmbed returned no embedding for the query.")
        return vectors[0]

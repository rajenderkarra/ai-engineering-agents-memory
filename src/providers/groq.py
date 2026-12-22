"""Groq model initialization."""

from typing import Any

from langchain.chat_models import init_chat_model

from config.settings import Settings


def create_chat_model(settings: Settings, *, max_retries: int = 5) -> Any:
    """Create the LangChain Groq chat model used by the checkpoint example."""
    settings.require_groq()
    return init_chat_model(
        settings.groq_model_id,
        model_provider="groq",
        temperature=0,
        max_retries=max_retries,
    )

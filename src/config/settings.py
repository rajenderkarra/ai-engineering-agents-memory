"""Centralized environment configuration."""

import os
from dataclasses import dataclass

from dotenv import load_dotenv


class ConfigurationError(ValueError):
    """Raised when required runtime configuration is missing or invalid."""


@dataclass(frozen=True, slots=True)
class Settings:
    groq_api_key: str | None
    groq_model_id: str
    groq_base_url: str
    aws_region: str
    mem0_dir: str
    mem0_llm_model: str

    @classmethod
    def from_env(cls) -> "Settings":
        load_dotenv()
        groq_api_key = os.getenv("GROQ_API_KEY") or None
        return cls(
            groq_api_key=groq_api_key,
            groq_model_id=os.getenv("GROQ_MODEL_ID", "openai/gpt-oss-120b"),
            groq_base_url=os.getenv("GROQ_BASE_URL", "https://api.groq.com/openai/v1"),
            aws_region=os.getenv(
                "AWS_REGION", os.getenv("AWS_DEFAULT_REGION", "us-east-1")
            ),
            mem0_dir=os.getenv("MEM0_DIR", ".mem0_course"),
            mem0_llm_model=os.getenv("MEM0_LLM_MODEL", "llama-3.3-70b-versatile"),
        )

    def require_groq(self) -> None:
        if not self.groq_api_key:
            raise ConfigurationError("GROQ_API_KEY is required for Groq inference.")

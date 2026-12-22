import pytest

from config.settings import Settings


@pytest.fixture
def settings() -> Settings:
    return Settings(
        groq_api_key="test-key",
        groq_model_id="openai/gpt-oss-120b",
        groq_base_url="https://api.groq.com/openai/v1",
        aws_region="us-east-1",
        mem0_dir=".mem0_course",
        mem0_llm_model="llama-3.3-70b-versatile",
    )

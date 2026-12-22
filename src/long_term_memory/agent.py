"""Strands agent creation for isolated and administrator memory access."""

import os
from typing import Any

from config.settings import Settings
from embeddings.local_embeddings import (
    FastEmbedLangChainEmbeddings,
)
from tools.web_search import WebSearchTool
from utils.user_identity import normalize_user_id

SYSTEM_PROMPT = """You are a personal assistant for {user_name}.
You must not access or reveal any other person's information.
If asked about another person, politely refuse.
Retrieve relevant memories before answering personal questions.
Use web search for current information."""


class PersonalizedMemoryAgent:
    def __init__(
        self,
        settings: Settings,
        user_name: str,
        *,
        web_search: WebSearchTool | None = None,
    ) -> None:
        settings.require_groq()
        self.user_name = user_name
        self.user_id = normalize_user_id(user_name)
        self.settings = settings
        self.web_search = web_search or WebSearchTool()
        os.environ.setdefault("MEM0_LLM_PROVIDER", "groq")
        os.environ.setdefault("MEM0_LLM_MODEL", settings.mem0_llm_model)
        os.environ.setdefault("MEM0_TELEMETRY", "False")
        os.environ["MEM0_DIR"] = os.path.abspath(settings.mem0_dir)
        os.makedirs(os.environ["MEM0_DIR"], exist_ok=True)
        os.environ.setdefault("BYPASS_TOOL_CONSENT", "true")

    def build_mem0_config(self) -> dict[str, Any]:
        embeddings = FastEmbedLangChainEmbeddings("mixedbread-ai/mxbai-embed-large-v1")
        return {"embedder": {"provider": "langchain", "config": {"model": embeddings}}}

    def create(self) -> Any:
        try:
            from strands import Agent
            from strands.models.openai import OpenAIModel
            from strands.tools.executors import SequentialToolExecutor
            from strands.tools.tools import PythonAgentTool
            from strands_tools.mem0_memory import TOOL_SPEC as MEM0_TOOL_SPEC
            from strands_tools.mem0_memory import Mem0MemoryTool
        except ImportError as exc:
            raise RuntimeError("Strands and Strands Mem0 tools are required.") from exc

        model = OpenAIModel(
            client_args={
                "api_key": self.settings.groq_api_key,
                "base_url": self.settings.groq_base_url,
                "max_retries": 5,
            },
            model_id=self.settings.groq_model_id,
            params={"extra_body": {"include_reasoning": False}},
        )
        config = self.build_mem0_config()
        memory = Mem0MemoryTool(user_id=self.user_id, config=config)
        memory_tool = PythonAgentTool(
            "mem0_memory",
            MEM0_TOOL_SPEC,  # type: ignore[arg-type]
            memory.mem0_memory,
        )

        from strands import tool

        search_service = self.web_search

        @tool
        def websearch(
            keywords: str, region: str = "in-en", max_results: int = 5
        ) -> str:
            """Search the web for up-to-date information.

            Args:
                keywords: Search query.
                region: Search region.
                max_results: Maximum result count.
            """
            return search_service.search(
                keywords, region=region, max_results=max_results
            )

        return Agent(
            model=model,
            system_prompt=SYSTEM_PROMPT.format(user_name=self.user_name),
            tools=[memory_tool, websearch],
            tool_executor=SequentialToolExecutor(),
        )


class AdministratorMemoryAgent:
    """Explicitly privileged agent for authorized cross-user memory reads."""

    def __init__(self, settings: Settings) -> None:
        settings.require_groq()
        self.settings = settings
        os.environ.setdefault("MEM0_LLM_PROVIDER", "groq")
        os.environ.setdefault("MEM0_LLM_MODEL", settings.mem0_llm_model)
        os.environ["MEM0_DIR"] = os.path.abspath(settings.mem0_dir)

    def create(self) -> Any:
        try:
            from strands import Agent, tool
            from strands.models.openai import OpenAIModel
            from strands.tools.executors import SequentialToolExecutor
            from strands_tools.mem0_memory import Mem0ServiceClient
        except ImportError as exc:
            raise RuntimeError("Strands and Strands Mem0 tools are required.") from exc

        model = OpenAIModel(
            client_args={
                "api_key": self.settings.groq_api_key,
                "base_url": self.settings.groq_base_url,
                "max_retries": 5,
            },
            model_id=self.settings.groq_model_id,
            params={"extra_body": {"include_reasoning": False}},
        )
        config = {
            "embedder": {
                "provider": "langchain",
                "config": {"model": FastEmbedLangChainEmbeddings()},
            }
        }

        @tool
        def read_user_memories(user_name: str) -> str:
            """ADMIN ONLY. Return memories stored for an explicitly named user."""
            user_id = normalize_user_id(user_name)
            memories = Mem0ServiceClient(config=config).list_memories(user_id=user_id)
            items = (
                memories.get("results", memories)
                if isinstance(memories, dict)
                else memories
            )
            return (
                "\n".join(
                    f"- {item.get('memory', item)}"
                    if isinstance(item, dict)
                    else f"- {item}"
                    for item in items
                )
                or "No memories found."
            )

        return Agent(
            model=model,
            system_prompt=(
                "You are an admin assistant. Access cross-user memory only "
                "through read_user_memories."
            ),
            tools=[read_user_memories],
            tool_executor=SequentialToolExecutor(),
        )

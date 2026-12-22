"""DuckDuckGo web search tool."""

import logging
from collections.abc import Callable
from typing import Any

logger = logging.getLogger(__name__)


class WebSearchTool:
    def __init__(
        self,
        *,
        region: str = "in-en",
        max_results: int = 5,
        ddgs_factory: Callable[[], Any] | None = None,
    ) -> None:
        self.region = region
        self.max_results = max_results
        self._ddgs_factory = ddgs_factory

    def search(
        self,
        keywords: str,
        region: str | None = None,
        max_results: int | None = None,
    ) -> str:
        try:
            if self._ddgs_factory is None:
                from ddgs import DDGS

                ddgs = DDGS()
            else:
                ddgs = self._ddgs_factory()
            effective_region = region or self.region
            effective_max = max_results if max_results is not None else self.max_results
            results = ddgs.text(
                keywords,
                region=effective_region,
                max_results=max_results if max_results is not None else effective_max,
            )
            if not results:
                return "No results found."
            return str(results)
        except Exception as exc:
            logger.warning("Web search failed: %s", exc)
            return f"Exception: {exc}"

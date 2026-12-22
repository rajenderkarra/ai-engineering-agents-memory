from tools.web_search import WebSearchTool


def test_web_search_success() -> None:
    class DDGS:
        def text(self, *args, **kwargs):
            return [{"title": "Result"}]

    tool = WebSearchTool(ddgs_factory=DDGS)
    assert "Result" in tool.search("AI")


def test_web_search_empty() -> None:
    class DDGS:
        def text(self, *args, **kwargs):
            return []

    tool = WebSearchTool(ddgs_factory=DDGS)
    assert tool.search("nothing") == "No results found."


def test_web_search_failure() -> None:
    class DDGS:
        def text(self, *args, **kwargs):
            raise RuntimeError("network down")

    tool = WebSearchTool(ddgs_factory=DDGS)
    assert "Exception: network down" in tool.search("AI")

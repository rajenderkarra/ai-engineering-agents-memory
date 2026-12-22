"""LangChain tools for arithmetic calculations."""

from langchain.tools import tool
from pydantic import StrictInt


@tool
def add(a: StrictInt, b: StrictInt) -> int:
    """Add two integers and return the result."""
    if not isinstance(a, int) or isinstance(a, bool):
        raise TypeError("a must be an integer.")
    if not isinstance(b, int) or isinstance(b, bool):
        raise TypeError("b must be an integer.")
    return a + b


@tool
def multiply(a: StrictInt, b: StrictInt) -> int:
    """Multiply two integers and return the result."""
    if not isinstance(a, int) or isinstance(a, bool):
        raise TypeError("a must be an integer.")
    if not isinstance(b, int) or isinstance(b, bool):
        raise TypeError("b must be an integer.")
    return a * b

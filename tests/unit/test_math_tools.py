import pytest

from tools.math_tools import add, multiply


def test_add() -> None:
    assert add.invoke({"a": 2, "b": 3}) == 5


def test_multiply() -> None:
    assert multiply.invoke({"a": 4, "b": 5}) == 20


@pytest.mark.parametrize("tool", [add, multiply])
@pytest.mark.parametrize("bad_value", [True, 1.5, "2"])
def test_invalid_inputs(tool, bad_value) -> None:
    with pytest.raises((TypeError, ValueError)):
        tool.invoke({"a": bad_value, "b": 2})

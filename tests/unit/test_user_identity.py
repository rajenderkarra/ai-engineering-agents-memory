import pytest

from utils.user_identity import normalize_user_id


@pytest.mark.parametrize(
    ("name", "expected"),
    [
        ("Mona Mona", "mona_mona"),
        ("User-1.2", "user-1.2"),
        ("  Bunny Kaushik  ", "bunny_kaushik"),
    ],
)
def test_normalize_user_id(name: str, expected: str) -> None:
    assert normalize_user_id(name) == expected


def test_normalize_user_id_rejects_empty() -> None:
    with pytest.raises(ValueError):
        normalize_user_id("   ")

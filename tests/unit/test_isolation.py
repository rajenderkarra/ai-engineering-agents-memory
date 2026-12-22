from utils.user_identity import normalize_user_id


def test_two_users_have_distinct_memory_ids() -> None:
    assert normalize_user_id("Mona Mona") != normalize_user_id("Bunny Kaushik")

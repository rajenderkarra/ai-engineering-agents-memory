"""Safe normalization and binding of Mem0 user identities."""

import re

ALLOWED_USER_ID_PATTERN = re.compile(r"[^A-Za-z0-9_.-]")


def normalize_user_id(user_name: str) -> str:
    """Convert a display name to Mem0's permitted user ID character set."""
    normalized = ALLOWED_USER_ID_PATTERN.sub("_", user_name.strip().lower())
    if not normalized:
        raise ValueError("User name must produce a non-empty user ID.")
    return normalized

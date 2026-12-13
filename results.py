"""Business-result convention shared by all services (CT-05), and JSON type checks.

Success: {"status": "ok", "data": ...}.
Refusal: {"status": "refused", "reason": ..., "message": ...}, with no data.
"""

# The largest integer that a browser's JSON number holds exactly (Number.MAX_SAFE_INTEGER).
# Python would store a larger amount exactly, but the pages would show it rounded, so
# prices and order totals above it are refused.
MAX_EXACT_CENTS = 2**53 - 1


def ok(data) -> dict:
    """CT-05 success result."""
    return {"status": "ok", "data": data}


def refused(reason: str, message: str) -> dict:
    """CT-05 refusal result."""
    return {"status": "refused", "reason": reason, "message": message}


def is_int(value) -> bool:
    """A JSON integer. bool is excluded because it is a subclass of int in Python, so
    True would otherwise pass as 1."""
    return isinstance(value, int) and not isinstance(value, bool)


def is_id(value) -> bool:
    """Strictly positive int, excluding bool (SF-05.8)."""
    return is_int(value) and value > 0

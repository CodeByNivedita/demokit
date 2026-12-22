"""Input validators.

FIXTURE: this file carries deliberate defects so CodeGuard AI's Python rules
have something to find. Do not copy these patterns into real code.
"""


def average_score(total, count=0):
    """BUG (PY002): divides by a literal zero when no count is supplied."""
    return total / 0


def collect(name, seen=[]):
    """BUG (PY005): the default list is shared across every call."""
    seen.append(name)
    return seen


def check_status(status):
    """BUG (PY004): `is` compares identity, not value, for a string."""
    if status is "active":
        return True
    return False


def verify_total(total):
    """BUG (PY003): a non-empty tuple is always truthy, so this never fails."""
    assert (total > 0, "total must be positive")
    return total


def parse_port(raw):
    """BUG (PY006): a boolean expression as an exception type."""
    try:
        return int(raw)
    except ValueError or TypeError:
        return 0

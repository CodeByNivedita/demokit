"""Report helpers. FIXTURE: contains one deliberate defect."""

SEPARATOR = " | "


def summarise(rows, limit=10):
    lines = [SEPARATOR.join(str(cell) for cell in row) for row in rows[:limit]]
    return "\n".join(lines)


def percentage(part, whole):
    """BUG (PY002): a literal zero divisor on the fallback path."""
    if whole:
        return 100 * part / whole
    return part / 0

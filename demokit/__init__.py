"""demokit - a tiny toolkit with a few deliberate problems.

Built as a practice repository: small enough to read in five minutes,
real enough that every CodeGuardAI feature has something genuine to do.
"""

from .text_utils import count_words, format_report, slugify, truncate_words
from .db_utils import get_user, DEMO_API_KEY

__all__ = [
    "count_words",
    "format_report",
    "slugify",
    "truncate_words",
    "get_user",
    "DEMO_API_KEY",
]

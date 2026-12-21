"""Only count_words has a test. truncate_words, slugify, format_report and
db_utils.get_user are left untested on purpose - targets for Generate Tests.
"""

from demokit.text_utils import count_words


def test_count_words():
    assert count_words("hello world") == 2
    assert count_words("") == 0

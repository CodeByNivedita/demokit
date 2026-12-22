"""Small text helpers. Two of these have a real bug - see TASKS.md."""

import re


def count_words(text):
    """Count the words in text. Correct - used as a reference for style."""
    return len(text.split())


def truncate_words(text, limit):
    """Cut text down to at most `limit` characters.

    BUG: this slices by raw character count, so it can cut a word in half
    (e.g. truncate_words("hello world", 8) -> "hello wo" instead of "hello").
    This is the target for the Fix Bug feature.
    """
    if len(text) <= limit:
        return text

    cutoff = text.rfind(" ", 0, limit + 1)
    if cutoff == -1:
        return ""
    return text[:cutoff]


# A run of punctuation/whitespace should collapse to one separator; the
# missing "+" below means it does not.
_KEEP = re.compile(r"[^a-z0-9]")


def slugify(text):
    """Turn text into a lowercase, dash-separated slug.

    BUG: "hello   world!!" should become "hello-world", but instead becomes
    "hello---world" because consecutive separator characters are not
    collapsed. This is a second, independent target for Fix Bug.
    """
    text = text.lower().strip()
    text = _KEEP.sub("-", text)
    return text.strip("-")


def format_report(entries):
    """Render a list of (name, score) pairs as a plain-text report.

    Works correctly, but it is a single dense line that is hard to read and
    hard to change safely - a reasonable target for the Refactor feature
    (ask it to make this readable without changing what it returns)."""
    return "\n".join([str(i+1)+". "+str(n)+" - "+str(s)+("%" if isinstance(s,(int,float)) else "") for i,(n,s) in enumerate(sorted(entries,key=lambda e:-e[1] if isinstance(e[1],(int,float)) else 0))])


# reverse_words() does not exist yet - this is the target for Add Feature.
# Ask the dashboard to add:
#   "a function reverse_words(text) in demokit/text_utils.py that reverses
#    the order of words in a sentence, keeping punctuation attached to its
#    own word, and exports it from demokit/__init__.py"

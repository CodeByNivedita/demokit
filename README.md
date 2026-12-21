# demokit

A tiny Python toolkit, built on purpose to demo all six CodeGuardAI dashboard
features on one small, readable codebase. Nothing here is production code;
every "problem" below is intentional and labeled in a comment at its source.

## What's inside

| File | What's there |
|---|---|
| `demokit/text_utils.py` | `truncate_words()` and `slugify()` each have a real bug; `format_report()` works but is unreadable; `reverse_words()` doesn't exist yet |
| `demokit/db_utils.py` | `get_user()` builds its SQL query by string formatting - a classic SQL-injection pattern - plus one hardcoded demo API key |
| `tests/test_text_utils.py` | only covers `count_words()`, leaving the rest untested |

## Which feature maps to what

See `TASKS.md` for exact prompts to paste into each dashboard tab.

1. **Fix Bug** - `truncate_words()` or `slugify()`
2. **Add Feature** - add `reverse_words()`
3. **Refactor Code** - clean up `format_report()`
4. **Generate Tests** - cover `truncate_words()`, `slugify()`, or `get_user()`
5. **Analyse Code** - run on the whole repo
6. **Security Audit** - `demokit/db_utils.py`

## Running it locally

```
pip install -e .
pytest -q
```

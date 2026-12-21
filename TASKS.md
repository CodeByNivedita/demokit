# Dashboard me paste karne ke liye exact prompts

Repo import karne ke baad, har tab me ye bilkul copy-paste kar dena.

## 1. Fix Bug
```
truncate_words() in demokit/text_utils.py cuts a word in half instead of
stopping at the last whole word before the limit.
```
(Dusra option: slugify() punctuation ya spaces ke multiple runs ko ek
separator me collapse nahi karta.)

## 2. Add Feature
```
Add a function reverse_words(text) in demokit/text_utils.py that reverses
the order of words in a sentence, keeping punctuation attached to its own
word, and export it from demokit/__init__.py.
```

## 3. Refactor Code
```
Make format_report() in demokit/text_utils.py readable - break the one-line
expression into clear steps - without changing what it returns.
```

## 4. Generate Tests
```
In the existing file tests/test_text_utils.py, add a new test function named test_truncate_words right after the existing test_count_words function, without changing anything else in the file. It should test a normal case and the edge case where the character limit falls in the middle of a word.
```

## 5. Analyse Code
```
Review the whole repository and point out anything worth improving.
```

## 6. Security Audit
```
Review demokit/db_utils.py for security issues.
```
(SQL-injection pattern in get_user() aur hardcoded DEMO_API_KEY dono pakadna
chahiye.)

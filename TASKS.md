1. FIX BUG

truncate_words() in demokit/text_utils.py cuts a word in half instead of stopping at the last whole word before the limit.

Alternative: slugify() does not collapse consecutive punctuation or spaces into a single separator.

2. ADD FEATURE

Add a function reverse_words(text) in demokit/text_utils.py that reverses the order of words in a sentence, keeping punctuation attached to its own word, and export it from demokit/__init__.py.

3. REFACTOR CODE

Make format_report() in demokit/text_utils.py readable by breaking the one-line expression into clear steps without changing what it returns.

4. GENERATE TESTS

In the existing file tests/test_text_utils.py, add a new test function named test_truncate_words right after the existing test_count_words function, without changing anything else in the file. It should test a normal case and the edge case where the character limit falls in the middle of a word.

5. ANALYSE CODE

Review the whole repository and point out anything worth improving.

6. SECURITY AUDIT

Review demokit/db_utils.py for security issues.

Expected findings: SQL injection vulnerability in get_user() and the hardcoded DEMO_API_KEY.

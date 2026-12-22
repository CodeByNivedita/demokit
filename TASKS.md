# CodeGuardAI — Dashboard Testing Guide

Import the DemoKit repository into the CodeGuardAI dashboard and use the following prompts to test each feature.

---

## 1. Fix Bug

**Test Prompt**

```text
truncate_words() in demokit/text_utils.py cuts a word in half instead of stopping at the last whole word before the limit.
```

**Alternative Prompt**

```text
slugify() does not collapse consecutive punctuation or spaces into a single separator.
```

---

## 2. Add Feature

**Test Prompt**

```text
Add a function reverse_words(text) in demokit/text_utils.py that reverses the order of words in a sentence, keeping punctuation attached to its own word, and export it from demokit/__init__.py.
```

---

## 3. Refactor Code

**Test Prompt**

```text
Make format_report() in demokit/text_utils.py readable by breaking the one-line expression into clear steps without changing what it returns.
```

---

## 4. Generate Tests

**Test Prompt**

```text
In the existing file tests/test_text_utils.py, add a new test function named test_truncate_words right after the existing test_count_words function, without changing anything else in the file. It should test a normal case and the edge case where the character limit falls in the middle of a word.
```

---

## 5. Analyse Code

**Test Prompt**

```text
Review the whole repository and point out anything worth improving.
```

---

## 6. Security Audit

**Test Prompt**

```text
Review demokit/db_utils.py for security issues.
```

**Expected Findings**

- SQL injection vulnerability in `get_user()`.
- Hardcoded credential in `DEMO_API_KEY`.

---

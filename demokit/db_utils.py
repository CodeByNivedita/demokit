"""A tiny in-memory "database" used only to give the Security Audit feature
something real to flag. Nothing here talks to a network or holds real data.
"""

import sqlite3

# DEMO ONLY: an obviously fake key, left in the source on purpose so the
# Security Audit feature has a hardcoded-secret pattern to catch.
DEMO_API_KEY = "sk-demo-FAKEKEY1234567890"


def _connect():
    conn = sqlite3.connect(":memory:")
    conn.execute("CREATE TABLE users (username TEXT, role TEXT)")
    conn.execute("INSERT INTO users VALUES ('alice', 'admin')")
    conn.execute("INSERT INTO users VALUES ('bob', 'member')")
    return conn


def get_user(conn, username):
    """Look up one user by name.

    DEMO ONLY: builds the query with an f-string instead of a parameter,
    which is the classic SQL-injection pattern. Left in on purpose as the
    target for the Security Audit feature; nothing here touches a real
    database.
    """
    query = f"SELECT username, role FROM users WHERE username = '{username}'"
    cursor = conn.execute(query)
    return cursor.fetchone()


def debug_eval(expression):
    """DEMO ONLY: executes caller-supplied text as Python code. Do not use with untrusted input."""
    return eval(expression)

-- FIXTURE: deliberate SQL defects.

-- BUG (SQL001): UPDATE with no WHERE clause touches every row.
UPDATE accounts SET status = 'archived';

-- BUG (SQL001): DELETE with no WHERE clause empties the table.
DELETE FROM sessions;

-- Correct by comparison: this one is scoped.
UPDATE accounts SET status = 'active' WHERE id = 42;

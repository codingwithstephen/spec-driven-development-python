-- Written for this lesson as an example of an over-built plan.
CREATE TABLE users (
    id            INTEGER PRIMARY KEY,   -- R1
    name          TEXT NOT NULL,         -- R1
    email         TEXT UNIQUE,
    password_hash TEXT
);
CREATE TABLE groups (
    id            INTEGER PRIMARY KEY,   -- R1
    name          TEXT NOT NULL,         -- R1
    owner_id      INTEGER REFERENCES users (id),
    currency      TEXT DEFAULT 'EUR'
);
CREATE TABLE memberships (
    group_id      INTEGER REFERENCES groups (id),   -- R1
    user_id       INTEGER REFERENCES users (id),    -- R1
    role          TEXT DEFAULT 'member',
    balance_cents INTEGER DEFAULT 0
);
CREATE TABLE categories (
    id            INTEGER PRIMARY KEY,
    name          TEXT,
    icon          TEXT
);
CREATE TABLE expenses (
    id            INTEGER PRIMARY KEY,   -- R3
    group_id      INTEGER REFERENCES groups (id),   -- R3
    paid_by       INTEGER REFERENCES users (id),    -- R3
    description   TEXT,                  -- R3
    total_cents   INTEGER,               -- R3
    category_id   INTEGER REFERENCES categories (id),
    currency      TEXT DEFAULT 'EUR',
    exchange_rate REAL DEFAULT 1.0,
    updated_at    TEXT,
    deleted_at    TEXT
);
CREATE TABLE shares (
    expense_id    INTEGER REFERENCES expenses (id),   -- R4
    user_id       INTEGER REFERENCES users (id),      -- R4
    cents         INTEGER                -- R4, R5
);
CREATE TABLE audit_log (
    id            INTEGER PRIMARY KEY,
    user_id       INTEGER REFERENCES users (id),
    action        TEXT,
    created_at    TEXT
);

CREATE TABLE IF NOT EXISTS groups (
    id          INTEGER PRIMARY KEY,            -- R1
    name        TEXT    NOT NULL                -- R1
);
CREATE TABLE IF NOT EXISTS members (
    group_id    INTEGER NOT NULL REFERENCES groups (id),   -- R1
    name        TEXT    NOT NULL,               -- R1
    PRIMARY KEY (group_id, name)
);
CREATE TABLE IF NOT EXISTS expenses (
    id          INTEGER PRIMARY KEY,            -- R3, R7
    group_id    INTEGER NOT NULL,               -- R3
    paid_by     TEXT    NOT NULL,               -- R3
    description TEXT    NOT NULL,               -- R3
    total_cents INTEGER NOT NULL CHECK (total_cents > 0),  -- R3
    UNIQUE (id, group_id),
    FOREIGN KEY (group_id, paid_by) REFERENCES members (group_id, name)
);
CREATE TABLE IF NOT EXISTS shares (
    expense_id  INTEGER NOT NULL,               -- R4, R7
    group_id    INTEGER NOT NULL,               -- R8
    member      TEXT    NOT NULL,               -- R4, R8
    cents       INTEGER NOT NULL,               -- R4, R5
    PRIMARY KEY (expense_id, member),
    FOREIGN KEY (expense_id, group_id) REFERENCES expenses (id, group_id) ON DELETE CASCADE,
    FOREIGN KEY (group_id, member) REFERENCES members (group_id, name)
);
CREATE TABLE IF NOT EXISTS payments (
    id          INTEGER PRIMARY KEY,            -- R9
    group_id    INTEGER NOT NULL,               -- R9
    paid_by     TEXT    NOT NULL,               -- R9
    paid_to     TEXT    NOT NULL,               -- R9
    cents       INTEGER NOT NULL CHECK (cents > 0),   -- R9
    CHECK (paid_by <> paid_to),
    FOREIGN KEY (group_id, paid_by) REFERENCES members (group_id, name),
    FOREIGN KEY (group_id, paid_to) REFERENCES members (group_id, name)
);

CREATE TABLE IF NOT EXISTS groups (
    id          INTEGER PRIMARY KEY,
    name        TEXT    NOT NULL
);
CREATE TABLE IF NOT EXISTS members (
    group_id    INTEGER NOT NULL REFERENCES groups (id),
    name        TEXT    NOT NULL,
    PRIMARY KEY (group_id, name)
);
CREATE TABLE IF NOT EXISTS expenses (
    id          INTEGER PRIMARY KEY,
    group_id    INTEGER NOT NULL,
    paid_by     TEXT    NOT NULL,
    description TEXT    NOT NULL,
    total_cents INTEGER NOT NULL CHECK (total_cents > 0),
    UNIQUE (id, group_id),
    FOREIGN KEY (group_id, paid_by) REFERENCES members (group_id, name)
);
CREATE TABLE IF NOT EXISTS shares (
    expense_id  INTEGER NOT NULL,
    group_id    INTEGER NOT NULL,
    member      TEXT    NOT NULL,
    cents       INTEGER NOT NULL,
    PRIMARY KEY (expense_id, member),
    FOREIGN KEY (expense_id, group_id) REFERENCES expenses (id, group_id) ON DELETE CASCADE,
    FOREIGN KEY (group_id, member) REFERENCES members (group_id, name)
);
CREATE TABLE IF NOT EXISTS payments (
    id          INTEGER PRIMARY KEY,
    group_id    INTEGER NOT NULL,
    paid_by     TEXT    NOT NULL,
    paid_to     TEXT    NOT NULL,
    cents       INTEGER NOT NULL CHECK (cents > 0),
    CHECK (paid_by <> paid_to),
    FOREIGN KEY (group_id, paid_by) REFERENCES members (group_id, name),
    FOREIGN KEY (group_id, paid_to) REFERENCES members (group_id, name)
);

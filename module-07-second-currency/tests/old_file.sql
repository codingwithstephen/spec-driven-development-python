-- A data file as SplitIt wrote it before this change.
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

INSERT INTO groups   VALUES (1, 'Trip');
INSERT INTO members  VALUES (1, 'Ana'), (1, 'Ben'), (1, 'Cy');
INSERT INTO expenses (id, group_id, paid_by, description, total_cents) VALUES (1, 1, 'Ana', 'Dinner', 9000);
INSERT INTO shares   VALUES (1, 1, 'Ana', 3000), (1, 1, 'Ben', 3000), (1, 1, 'Cy', 3000);
INSERT INTO payments (id, group_id, paid_by, paid_to, cents) VALUES (1, 1, 'Ben', 'Ana', 1000);

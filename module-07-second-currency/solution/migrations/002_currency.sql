BEGIN;
ALTER TABLE expenses ADD COLUMN currency TEXT NOT NULL DEFAULT 'EUR';
ALTER TABLE payments ADD COLUMN currency TEXT NOT NULL DEFAULT 'EUR';
ALTER TABLE expenses RENAME COLUMN total_cents TO amount;
ALTER TABLE shares   RENAME COLUMN cents TO amount;
ALTER TABLE payments RENAME COLUMN cents TO amount;
PRAGMA user_version = 2;
COMMIT;

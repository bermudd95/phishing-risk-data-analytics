-- Phishing simulation analytics schema (SQLite)
-- Synthetic training data only — not real employee records.

PRAGMA foreign_keys = ON;

CREATE TABLE IF NOT EXISTS departments (
  department_id   INTEGER PRIMARY KEY,
  name            TEXT NOT NULL UNIQUE
);

CREATE TABLE IF NOT EXISTS users (
  user_id         INTEGER PRIMARY KEY,
  employee_code   TEXT NOT NULL UNIQUE,
  department_id   INTEGER NOT NULL REFERENCES departments(department_id),
  role_title      TEXT
);

CREATE TABLE IF NOT EXISTS campaigns (
  campaign_id     INTEGER PRIMARY KEY,
  name            TEXT NOT NULL,
  pretext_type    TEXT NOT NULL,  -- e.g. urgency_payroll, credential_expiry
  sent_at         TEXT NOT NULL   -- ISO-8601
);

CREATE TABLE IF NOT EXISTS events (
  event_id        INTEGER PRIMARY KEY,
  campaign_id     INTEGER NOT NULL REFERENCES campaigns(campaign_id),
  user_id         INTEGER NOT NULL REFERENCES users(user_id),
  delivered       INTEGER NOT NULL CHECK (delivered IN (0, 1)),
  opened          INTEGER NOT NULL CHECK (opened IN (0, 1)),
  clicked         INTEGER NOT NULL CHECK (clicked IN (0, 1)),
  submitted_creds INTEGER NOT NULL CHECK (submitted_creds IN (0, 1)),
  event_at        TEXT NOT NULL
);

CREATE INDEX IF NOT EXISTS idx_events_user ON events(user_id);
CREATE INDEX IF NOT EXISTS idx_events_campaign ON events(campaign_id);
CREATE INDEX IF NOT EXISTS idx_users_dept ON users(department_id);

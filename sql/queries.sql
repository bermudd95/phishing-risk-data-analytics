-- Analysis queries for the phishing simulation SQLite schema.
-- Run after loading synthetic data (see scripts/load_and_analyze.py).
-- Failure rate = credential submissions / delivered (not click rate).

-- 1) Department failure rate (credential submissions / delivered)
SELECT
  d.name AS department,
  COUNT(*) AS delivered,
  SUM(e.submitted_creds) AS credential_submissions,
  ROUND(100.0 * SUM(e.submitted_creds) / COUNT(*), 1) AS failure_rate_pct
FROM events e
JOIN users u ON u.user_id = e.user_id
JOIN departments d ON d.department_id = u.department_id
WHERE e.delivered = 1
GROUP BY d.name
ORDER BY failure_rate_pct DESC;

-- 2) Pretext susceptibility (click rate vs submit rate)
SELECT
  c.pretext_type,
  COUNT(*) AS delivered,
  SUM(e.clicked) AS clicks,
  SUM(e.submitted_creds) AS submits,
  ROUND(100.0 * SUM(e.clicked) / COUNT(*), 1) AS click_rate_pct,
  ROUND(100.0 * SUM(e.submitted_creds) / COUNT(*), 1) AS submit_rate_pct
FROM events e
JOIN campaigns c ON c.campaign_id = e.campaign_id
WHERE e.delivered = 1
GROUP BY c.pretext_type
ORDER BY submit_rate_pct DESC;

-- 3) Repeat submitters (users with >= 2 credential submissions)
-- GROUP BY includes all non-aggregated selected columns for PostgreSQL / SQL Server portability.
SELECT
  u.employee_code,
  d.name AS department,
  COUNT(*) AS submission_count
FROM events e
JOIN users u ON u.user_id = e.user_id
JOIN departments d ON d.department_id = u.department_id
WHERE e.submitted_creds = 1
GROUP BY u.user_id, u.employee_code, d.name
HAVING COUNT(*) >= 2
ORDER BY submission_count DESC, d.name, u.employee_code;

-- 4) Funnel by department
SELECT
  d.name AS department,
  SUM(e.delivered) AS delivered,
  SUM(e.opened) AS opened,
  SUM(e.clicked) AS clicked,
  SUM(e.submitted_creds) AS submitted
FROM events e
JOIN users u ON u.user_id = e.user_id
JOIN departments d ON d.department_id = u.department_id
GROUP BY d.name
ORDER BY submitted DESC;

-- 5) Rank departments by failure rate (CTE + window function)
WITH dept_rates AS (
  SELECT
    d.name AS department,
    COUNT(*) AS delivered,
    SUM(e.submitted_creds) AS credential_submissions,
    ROUND(100.0 * SUM(e.submitted_creds) / COUNT(*), 1) AS failure_rate_pct
  FROM events e
  JOIN users u ON u.user_id = e.user_id
  JOIN departments d ON d.department_id = u.department_id
  WHERE e.delivered = 1
  GROUP BY d.name
)
SELECT
  department,
  delivered,
  credential_submissions,
  failure_rate_pct,
  RANK() OVER (ORDER BY failure_rate_pct DESC) AS failure_rank
FROM dept_rates
ORDER BY failure_rank, department;

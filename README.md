# Phishing Human Risk Analytics & Behavioral Assessment

[![tests](https://github.com/bermudd95/phishing-risk-data-analytics/actions/workflows/tests.yml/badge.svg)](https://github.com/bermudd95/phishing-risk-data-analytics/actions/workflows/tests.yml)

**Data note (read first):** All metrics, narrative reports, the Excel workbook summaries, and the SQLite sample are **synthetic training data**. They illustrate analysis methods. They are not measurements from a real employer or real employees.

> 📌 **Portfolio note:** Companion project related to the [SOC Attack Detection & Incident Response Suite](https://github.com/bermudd95/soc-attack-detection-labs). Focus is security-awareness / human-risk analytics (GRC-adjacent), not network attack detection.

## Project Scope

This project analyzes a **synthetic, enterprise-style phishing simulation dataset** to practice modeling human risk exposure, quantifying departmental click-through and credential-submission rates, and identifying repeated credential submissions. Outputs are meant for awareness prioritization and control design exercises—not for performance scoring of real people.

## Dataset size and generation

The **authoritative relational sample** is the SQLite path: a **seeded, reproducible** dataset in `scripts/load_and_analyze.py` (hard-coded inserts; same input always yields the same database).

| Entity | Count |
| --- | --- |
| Departments | 5 (Finance, HR, Engineering, Sales, Operations) |
| Users | 10 |
| Campaigns | 3 (urgency payroll, credential expiry, benefits notice) |
| Events | 25 delivered simulation rows |

This is intentionally small so the SQL and metric logic are easy to inspect. It is not a statistical sample of any organization.

**Separate illustrative scenario:** `dataset-metrics.md`, `executive-report.md`, and the Excel workbook describe a **larger fictional 500-user narrative** for presentation practice. Those numbers are **not** produced by the SQLite seed. When citing this repo, use the SQLite figures (10 users, 25 events) unless you clearly label the 500-user story as a separate mock briefing.

## Metric definitions

| Metric | Definition in this repo |
| --- | --- |
| **Failure rate (credential)** | Credential submissions ÷ emails delivered × 100. This is **not** the same as click rate. Do not compare it directly to vendor “phish click rate” benchmarks unless the denominator and success criteria match. |
| **Click rate** | Clicks ÷ emails delivered × 100. Intermediate funnel step only. |
| **Repeat submitters (≥2 credential submissions)** | Count of users with **≥ 2** credential submissions across campaigns. This is a **headcount**, not a composite “index” or risk score. |

Words such as “failure” and “repeat” describe simulation outcomes for training. On real programs they should feed coaching and control design, not automatic discipline (see Fair use).

## SQL analysis path

The repo includes a **stdlib SQLite** workflow alongside the original spreadsheet materials:

| Path | Purpose |
| --- | --- |
| `sql/schema.sql` | Normalized tables: departments, users, campaigns, events |
| `sql/queries.sql` | Department rates, pretext susceptibility, repeat submitters, funnel, ranked CTE |
| `scripts/load_and_analyze.py` | Builds `data/phishing_sim.db`, prints core metrics, exports CSV |
| `tests/test_metrics.py` | Stdlib unittest: loader rates must match the README tables |
| `.github/workflows/tests.yml` | Runs the unit tests on every push and pull request |

```bash
python3 scripts/load_and_analyze.py
python3 -m unittest tests/test_metrics.py -v
# optional: sqlite3 data/phishing_sim.db < sql/queries.sql
```

Queries use joins, aggregation, and `HAVING` filters common in awareness and GRC reporting (department ranking, multi-campaign submitters), plus a CTE that ranks departments by failure rate.

**Repeat-submitter filter (`HAVING`):**

```sql
SELECT u.employee_code, d.name AS department, COUNT(*) AS submission_count
FROM events e
JOIN users u ON u.user_id = e.user_id
JOIN departments d ON d.department_id = u.department_id
WHERE e.submitted_creds = 1
GROUP BY u.user_id, u.employee_code, d.name
HAVING COUNT(*) >= 2
ORDER BY submission_count DESC;
```

### Sample output (from the loader)

Illustrative only—values come from the seeded sample above. Locked by `tests/test_metrics.py`.

**1) Department failure rate (submissions / delivered)**

| Department | Delivered | Submissions | Failure rate |
| --- | --- | --- | --- |
| HR | 5 | 2 | 40.0% |
| Finance | 8 | 3 | 37.5% |
| Sales | 5 | 0 | 0.0% |
| Engineering | 5 | 0 | 0.0% |
| Operations | 2 | 0 | 0.0% |

**2) Pretext susceptibility**

| Pretext | Delivered | Clicks | Submissions | Click rate | Submit rate |
| --- | --- | --- | --- | --- | --- |
| urgency_payroll | 10 | 5 | 3 | 50.0% | 30.0% |
| benefits_notice | 5 | 2 | 1 | 40.0% | 20.0% |
| credential_expiry | 10 | 3 | 1 | 30.0% | 10.0% |

**3) Repeat submitters (≥2 credential submissions)**

| Employee code | Department | Submissions |
| --- | --- | --- |
| E1001 | Finance | 2 |
| E2001 | HR | 2 |

## Illustrative results from the synthetic sample

The sample was **constructed** to show the method (joins, rates, multi-campaign submitters). Department and pretext differences exist because the seed was written that way—not because the analysis discovered real organizational patterns.

- Credential-submission rates differ by department in the seeded data (by design).
- Urgency-style pretexts are wired to produce more interactions than neutral notices in the sample.
- Users with more than one submission are listed so analysts can practice prioritization workflows.

## Fair use

If similar methods are applied to **real** simulation or production telemetry:

- Handle user-level results under applicable privacy and employment rules.
- Prefer aggregate reporting for leadership; use individual detail for **awareness and coaching**, not discipline by default.
- Credential submission in a simulated exercise is a training signal, not proof of malicious intent.

This matches the non-accusatory framing used in the Blackridge converged loss-prevention lab (leads vs verified findings).

## Tech stack & methods

* **SQL:** SQLite schema, analysis queries (including CTE ranking), and a stdlib Python loader
* **Spreadsheet:** Excel workbook with formulas such as `COUNTIFS` / `VLOOKUP` and pivot-style summaries (500-user illustrative scenario)
* **Visualization:** Risk dashboard **mockups** and departmental heatmaps in the workbook (not a live BI app)
* **Tests / CI:** Stdlib `unittest` plus GitHub Actions on push and pull request

This repository does **not** ship a `pandas` / `matplotlib` pipeline. Analysis can be reproduced with SQLite and the loader alone.

## Limitations

- Small synthetic SQLite sample (10 users, 3 campaigns, 25 events)—no statistical significance and no population inference.
- Single local SQLite file generated on demand; not a multi-tenant or warehouse-scale design.
- Seeded patterns can make “findings” look insightful when they only reflect how the data was written.
- The 500-user Markdown/Excel materials are a **separate** briefing exercise; do not mix those percentages with the SQLite tables.
- Not a substitute for a vendor phishing platform’s reporting or for legal/HR process design.

## Files

* `scripts/load_and_analyze.py` + `sql/` — authoritative 25-event relational sample
* `tests/test_metrics.py` — README table regression checks
* `.github/workflows/tests.yml` — CI workflow
* `dataset-metrics.md` / `executive-report.md` — **separate** 500-user illustrative narrative
* `Security Awareness Program Assessment & Phishing Simulation Analysis.xlsx` — workbook and mockups (illustrative scenario)
* `data/` — created locally by the loader (`phishing_sim.db`, CSV export); not required in git

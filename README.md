> 📌 **Portfolio Note:** This project is a standalone deep-dive module within the broader [SOC Attack Detection & Incident Response Suite](https://github.com/bermudd95/soc-attack-detection-labs).

# Phishing Human Risk Analytics & Behavioral Assessment

**Data note (read first):** All metrics, narrative reports, the Excel workbook summaries, and the SQLite sample are **synthetic training data**. They illustrate analysis methods. They are not measurements from a real employer or real employees.

## Project Scope

This project analyzes a **synthetic, enterprise-style phishing simulation dataset** to practice modeling human risk exposure, quantifying departmental click-through and credential-submission rates, and identifying repeated credential submissions. Outputs are meant for awareness prioritization and control design exercises—not for performance scoring of real people.

## Dataset size and generation

The SQLite path uses a **seeded, reproducible** sample defined in `scripts/load_and_analyze.py` (hard-coded inserts; same input always yields the same database).

| Entity | Count |
| --- | --- |
| Departments | 5 (Finance, HR, Engineering, Sales, Operations) |
| Users | 10 |
| Campaigns | 3 (urgency payroll, credential expiry, benefits notice) |
| Events | 25 delivered simulation rows |

This is intentionally small so the SQL and metric logic are easy to inspect. It is not a statistical sample of any organization.

## Metric definitions

| Metric | Definition in this repo |
| --- | --- |
| **Failure rate (credential)** | Credential submissions ÷ emails delivered × 100. This is **not** the same as click rate. Do not compare it directly to vendor “phish click rate” benchmarks unless the denominator and success criteria match. |
| **Click rate** | Clicks ÷ emails delivered × 100. Intermediate funnel step only. |
| **Repeat submitters** | Users with **≥ 2** credential submissions across campaigns. This is a **count of people**, not a composite “index” or risk score. |

Negative labels (e.g. “failure,” “repeat”) describe simulation outcomes for training. On real programs they should feed coaching and control design, not automatic discipline (see Fair use).

## SQL analysis path

The repo includes a **stdlib SQLite** workflow alongside the original spreadsheet materials:

| Path | Purpose |
| --- | --- |
| `sql/schema.sql` | Normalized tables: departments, users, campaigns, events |
| `sql/queries.sql` | Department failure rate, pretext susceptibility, repeat submitters, funnel |
| `scripts/load_and_analyze.py` | Builds `data/phishing_sim.db`, prints core metrics, exports CSV |

```bash
python3 scripts/load_and_analyze.py
# optional: sqlite3 data/phishing_sim.db < sql/queries.sql
```

Queries use joins, aggregation, and `HAVING` filters typical of SOC / GRC analytics (department ranking, multi-campaign submitters).

### Sample output (from the loader)

Illustrative only—values come from the seeded sample above.

**Department failure rate (submissions / delivered)**

| Department | Delivered | Submissions | Failure rate |
| --- | --- | --- | --- |
| Finance | 8 | 3 | 37.5% |
| HR | 5 | 2 | 40.0% |
| Sales | 5 | 0 | 0.0% |
| Engineering | 5 | 0 | 0.0% |
| Operations | 2 | 0 | 0.0% |

*(Exact counts depend on the inserts in `load_and_analyze.py`; re-run the script for the authoritative printout.)*

## Illustrative results from the synthetic sample

The sample was **constructed** so that some departments and pretexts show higher activity than others. These rows demonstrate how the queries surface differences; they are **not** discoveries about real Finance, HR, or Engineering populations.

- Credential-submission rates differ by department in the seeded data (by design).
- Urgency-style pretexts are wired to produce more interactions than neutral notices in the sample.
- Users with more than one submission are listed so analysts can practice prioritization workflows.

## Fair use

If similar methods are applied to **real** simulation or production telemetry:

- Treat user-level results under applicable privacy and employment rules.
- Prefer aggregate reporting for leadership; use individual detail for **awareness and coaching**, not punishment by default.
- Credential submission in a simulated exercise is a training signal, not proof of malicious intent.

This matches the non-accusatory framing used in the Blackridge converged loss-prevention lab (leads vs verified findings).

## Tech stack & methods

* **SQL:** SQLite schema, analysis queries, and a stdlib Python loader (`scripts/load_and_analyze.py`)
* **Spreadsheet:** Excel workbook with formulas such as `COUNTIFS` / `VLOOKUP` and pivot-style summaries
* **Visualization:** Risk dashboard **mockups** and departmental heatmaps in the workbook (not a live BI app)

This repository does **not** currently ship a required `pandas` / `matplotlib` pipeline; analysis can be reproduced with SQLite + the loader alone.

## Limitations

- Small synthetic sample (10 users, 3 campaigns, 25 events)—no statistical significance and no population inference.
- Single local SQLite file generated on demand; not a multi-tenant or warehouse-scale design.
- Seeded patterns can make “findings” look insightful when they only reflect how the data was written.
- Spreadsheet and Markdown narrative files may describe a larger illustrative scenario than the SQLite seed; prefer the script output when checking the relational path.
- Not a substitute for a vendor phishing platform’s reporting or for legal/HR process design.

## Files

* `Security Awareness Program Assessment & Phishing Simulation Analysis.xlsx` — workbook and mockups
* `dataset-metrics.md` / `executive-report.md` — narrative summaries (synthetic)
* `sql/` + `scripts/load_and_analyze.py` — relational analysis path
* `data/` — created locally by the loader (`phishing_sim.db`, CSV export); not required in git

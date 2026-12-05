> 📌 **Portfolio Note:** This project is a standalone deep-dive module within the broader [SOC Attack Detection & Incident Response Suite](https://github.com/bermudd95/soc-attack-detection-labs).

# Phishing Human Risk Analytics & Behavioral Assessment

## Project Scope
This project analyzes an enterprise phishing simulation dataset to model human risk exposure, quantify departmental click-through and credential-submission rates, and isolate repeated policy non-compliance. Outputs support awareness prioritization and control recommendations.

**Data note:** Metrics in the narrative reports and the SQLite sample are **synthetic training data**. They illustrate analysis methods; they are not measurements from a real employer.

## SQL analysis path (new)

In addition to spreadsheet / pandas-style analysis, the repo includes a **stdlib SQLite** workflow:

| Path | Purpose |
| --- | --- |
| `sql/schema.sql` | Normalized tables: departments, users, campaigns, events |
| `sql/queries.sql` | Department failure rate, pretext susceptibility, repeat offenders, funnel |
| `scripts/load_and_analyze.py` | Builds `data/phishing_sim.db`, prints core metrics, exports CSV |

```bash
python3 scripts/load_and_analyze.py
# optional: sqlite3 data/phishing_sim.db < sql/queries.sql
```

Queries emphasize joins, aggregation, and `HAVING` filters typical of SOC / GRC analytics (department risk ranking, repeat-offender index).

## Analytics & Metrics Framework

* **Exploitation Conversion Funnel:**
  * Emails delivered → opened → clicked → credential submitted
* **Key Metric Formulas:**
  * Department Failure Rate = (Submitted Credentials / Total Delivered) × 100
  * Repeat Offender Index = users with ≥ 2 credential submissions across campaigns

## Core Findings Summary (from the synthetic sample)

* Finance and HR show higher credential-submission rates than Engineering in the sample set.
* Urgency-based pretexts (e.g. payroll action) produce more interactions than neutral notices.
* Repeat submissions by the same synthetic identities are surfaced for follow-up awareness prioritization.

## Tech Stack & Methods
* **SQL:** SQLite schema + analysis queries (stdlib Python loader)
* **Data Processing:** Excel arrays (`COUNTIFS`, `VLOOKUP`, pivots), Python (`pandas`, `matplotlib` when used)
* **Visualization:** Risk dashboard mockups, departmental heatmaps (see workbook)

## Files

* `Security Awareness Program Assessment & Phishing Simulation Analysis.xlsx` — original workbook
* `dataset-metrics.md` / `executive-report.md` — narrative summaries
* `sql/` + `scripts/load_and_analyze.py` — relational analysis path

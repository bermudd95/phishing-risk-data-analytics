> 📌 **Portfolio Note:** This project is a standalone deep-dive module within the broader [SOC Attack Detection & Incident Response Suite](https://github.com/bermudd95/soc-attack-detection-labs).

# Phishing Human Risk Analytics & Behavioral Assessment

## Project Scope
This project analyzes a 500-user enterprise phishing simulation dataset to model human risk exposure, quantify departmental click-through rates, and isolate repeated security policy non-compliance. The output translates granular user action logs into strategic C-suite security recommendations.

## Analytics & Metrics Framework

* **Exploitation Conversion Funnel:**
  * Total Emails Delivered: 500
  * Emails Opened (Click-Through Risk): Evaluated per department
  * Credential Submissions (Critical Compromise): High-risk indicator tracking
* **Key Metric Formulas:**
  * $\text{Department Failure Rate} = \frac{\text{Submitted Credentials}}{\text{Total Delivered}} \times 100$
  * $\text{Repeat Offender Index} = \text{Users with } \ge 2 \text{ policy failures across 90 days}$

## Core Findings Summary

* **Highest Vulnerability Cohorts:** Finance and HR departments exhibited the highest credential submission rates (28% higher than enterprise baseline).
* **Payload Susceptibility:** Urgency-based pretexts (e.g., "Urgent Payroll Action Required") generated 3x more interactions than credential expiration notices.
* **Risk Reduction Roadmap:** Implemented mandatory micro-learning modules for repeat policy violators and deployed conditional access policies enforcing FIDO2 hardware tokens for high-risk departments.

## Tech Stack & Methods
* **Data Processing:** Advanced Excel data arrays (`COUNTIFS`, `VLOOKUP`, dynamic pivot modeling), Python (`pandas`, `matplotlib`)
* **Visualization:** Risk dashboard mockups, departmental blast-radius heatmaps

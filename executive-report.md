# Executive Human Risk Assessment & Mitigation Strategy

> **Illustrative briefing (not the SQLite seed).**  
> This narrative assumes a fictional **500-employee** simulation for presentation practice. It is **not** produced from `scripts/load_and_analyze.py`. Cite SQLite figures (10 users, 25 events) when describing the relational analysis path.

**Document Reference:** SEC-2026-Q2-PHISH01  
**Prepared By:** Cybersecurity Analyst Team (training exercise)

---

## 1. Executive Summary

During Q2 2026, a controlled, organization-wide phishing simulation targeted a cohort of 500 employees across five corporate business units. The objective was to evaluate the organizational human risk profile, map defensive reporting behaviors, and identify systemic technical or operational vulnerabilities against social engineering methodologies.

The global metrics show a moderate, industry-standard risk profile, yielding an **Actionable Click Rate of 5.0%** and an identical **Credential Submission Rate of 5.0%**. However, macroscopic telemetry hides a severe threat concentration: **100% of the organization's phishing risk is concentrated within the Finance Department.** Conversely, the **IT Department** demonstrated an exemplary safety culture, achieving a **67.0% Defensive Reporting Rate** and completely eliminating exploitation behaviors.

---

## 2. Tactical Threat Analysis

Isolating the data by distinct operating departments exposes severe behavioral variance across business units:

*   **Finance Department (Critical Risk):** Out of 100 Finance personnel, 25 executed the complete exploitation chain, leaking enterprise authentication details. Their reporting rate sat at a minimal 25%, leaving the Security Operations Center (SOC) blind during an active campaign.
*   **IT Department (Protected Perimeter):** Functioned as a collective human firewall. IT recorded 0% click metrics and translated interaction into a 67% reporting velocity with zero exploitation.

---

## 3. Strategic Action Plan & Remediation

1.  **Technical IAM Guardrails (Immediate):** Because 25 unique enterprise accounts simulated full credential submission, the Identity and Access Management (IAM) team should audit active Multi-Factor Authentication (MFA) enforcement and session invalidation rules for financial sub-nets.
2.  **Targeted Micro-Remediation (Short-Term):** Deploy a mandatory, targeted 15-minute micro-learning campaign for the Finance department focusing on high-impact social engineering styles (fraudulent invoice modifications, corporate spoofing).
3.  **Cultural Alignment (Long-Term):** Implement an internal security champion program. Acknowledge high-performing teams to reinforce the “Report Phishing” workflow, shifting perspective from passive avoidance to active participation.

---

## 4. Fair-use reminder (training materials)

On real programs, treat user-level outcomes under privacy and employment rules. Prefer aggregate leadership reporting; use individual detail for awareness and coaching, not discipline by default. Simulation credential submission is a training signal, not proof of malicious intent.

# SMT Incident Recovery

## From plant integration to faster recovery

This repository is a public-safe reconstruction of a manufacturing systems integration project from my work at **Northstar Manufacturing** (an anonymized company name). The original program integrated a newly acquired plant into the company's operating ecosystem. During discovery, I identified a focused opportunity on the SMT line: when a station incident occurred, ownership was resolved through cross-functional coordination rather than a fast, explicit routing workflow.

In the original two-week pilot and demo period, observed mean time to recovery (MTTR) moved from approximately **40–50 minutes to about 12 minutes**. The sample was small, so this is a directional pilot result rather than a production-scale benchmark.

## What is in this repository

- `site/` — the technical case-study site
- `prototype/` — a Streamlit reconstruction using synthetic data
- `data/` — invented station, owner, and incident records
- `docs/` — architecture, role lenses, assumptions, and confidentiality notes
- `evaluation/` — baseline versus pilot analysis

## Run the prototype

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r prototype/requirements.txt
streamlit run prototype/streamlit_app.py
```

The prototype demonstrates station-to-owner routing, alert generation, triage acknowledgement, recovery tracking, and MTTR comparison. It does not connect to Northstar Manufacturing, MES, Snowflake, Slack, or any internal system.

## Original environment

The original work involved enterprise application and data integration across a manufacturing environment, including MES, a data lake/Snowflake, dbt-style data models, Power Apps, Power BI, Microsoft 365, and notification workflows. This repository uses synthetic data and a lightweight local implementation to make the reasoning inspectable without exposing confidential artifacts.

## Role lenses

- **Product management:** turn an ambiguous integration mandate into a focused KPI-led use case.
- **Solutions engineering:** map stakeholder needs to a solution, architecture, demo, and business value.
- **Forward-deployed / deployment strategy:** work with operators in their environment, fit the workflow to real constraints, and move from pilot to adoption.

See the full case study at [`site/index.html`](site/index.html).

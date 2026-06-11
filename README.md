# Bid Process Tracker — Sales Pipeline Dashboard

A Python-based bid management lifecycle tracker that simulates how a consulting sales team monitors active deals through the full bid process — from qualification to submission. Produces a risk register, milestone plan, and executive dashboard.

## Overview

Bid management in professional services requires real-time visibility across multiple concurrent deals, each at a different lifecycle stage with different deadlines, team sizes, and win probabilities. This tool simulates that environment and demonstrates the analytical and coordination skills central to a Bid Management Analyst role.

## What this project covers

### Pipeline Management
- 24 active deals tracked across 6 bid lifecycle stages (Qualification → Win Strategy → Proposal Development → Internal Review → Client Presentation → Submitted)
- Total pipeline value calculation and probability-weighted expected value
- Priority scoring (High / Medium / Low) per deal

### Risk Register
- Automatic flagging of overdue deals and at-risk deals (≤7 days to deadline)
- Sorted risk register with client, stage, days remaining, and deal value
- Actionable output ready for management reporting

### Milestone Planning
- Auto-generated milestone plan for any deal in the pipeline
- Tracks 8 standard bid milestones from qualification to submission
- Status flags: Done / Active / Upcoming based on current date

### Dashboard Visualisation
- Pipeline value by stage (funnel view)
- Win probability distribution across all active deals
- Gantt-style timeline showing days to deadline by priority
- Service line breakdown of pipeline value

## Dataset

Synthetic bid pipeline with 24 deals across real German enterprise clients (Deutsche Bank, Allianz, BMW, Siemens, SAP, etc.) and Accenture service lines (Cloud, AI Strategy, ERP, Outsourcing, Cybersecurity). Generated with `numpy` seed 42.

## Sample Output

```
PIPELINE SUMMARY
Active deals:          24
Total pipeline value:  €354.7M
Expected value (prob): €159.5M
Overdue deals:          6  ← ACTION REQUIRED
At-risk (≤7 days):      1  ← MONITOR

RISK REGISTER
DEAL-007  Munich Re      Internal Review   -25 days   €23.5M   OVERDUE
DEAL-001  Deutsche Bank  Internal Review   -17 days   €15.2M   OVERDUE
```

## How to run

```bash
pip install -r requirements.txt
python bid_tracker.py
```

Outputs:
- `bid_pipeline_dashboard.png` — 4-panel executive dashboard
- `bid_pipeline_report.csv` — full deal pipeline export

## Skills demonstrated

`Python` · `Pandas` · `Matplotlib` · `Bid Lifecycle Management` · `Milestone Planning` · `Risk Identification` · `Pipeline Reporting` · `Stakeholder Communication`

## Relevance

Bid Management Analysts at consulting firms like Accenture are responsible for exactly this: tracking deals across lifecycle stages, identifying risks and priorities, maintaining milestone plans, and producing transparent status reports for deal teams and senior stakeholders.

## Author

**Mitesh Patole** — MSc Data Science, AI and Digital Business (GISMA University, Germany)  
[LinkedIn](https://linkedin.com/in/mitesh-patole-9a82b5219) · [GitHub](https://github.com/MiteshPatole)

"""
Bid Process Tracker & Pipeline Dashboard
==========================================
Simulates a bid management lifecycle tracker for a consulting
sales team. Tracks active deals through qualification, proposal
development, review, and submission stages.

Skills demonstrated:
- Bid lifecycle management (qualification → submission)
- Milestone planning and timeline tracking
- Risk identification and priority flagging
- Workstream coordination across deal teams
- Pipeline reporting and status dashboard

Author: Mitesh Patole
Dataset: Synthetic bid pipeline data (reproducible, seed=42)
Reference: Bid management best practices (APMP framework)
"""

import pandas as pd
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from datetime import datetime, timedelta
import warnings
warnings.filterwarnings('ignore')

NAVY, STEEL, TEAL, CORAL, AMBER, GREEN, MUTED = (
    '#0D2B4E','#1A3A5C','#2E86AB','#E84855','#F59E0B','#10B981','#6B7280')

print("="*65)
print("  Bid Process Tracker — Sales Pipeline Dashboard")
print("="*65)

np.random.seed(42)
n_deals = 24

# ── 1. Generate bid pipeline ────────────────────────────────────
clients   = ['Deutsche Bank','Allianz SE','BMW Group','Siemens AG',
             'Volkswagen AG','Commerzbank','Munich Re','SAP SE',
             'Bosch GmbH','Lufthansa Group','Merck KGaA','Bayer AG',
             'BASF SE','Deutsche Telekom','E.ON SE','RWE AG',
             'Henkel AG','Continental AG','ThyssenKrupp','Fresenius SE',
             'Daimler Truck','HeidelbergCement','Covestro AG','Evonik']

services  = ['Cloud Migration','IT System Integration','Data & AI Strategy',
             'Cybersecurity','Digital Transformation','ERP Implementation',
             'Outsourcing','Strategy & Consulting','Business Process Services']

stages    = ['Qualification','Win Strategy','Proposal Development',
             'Internal Review','Client Presentation','Submitted']

stage_weights = [0.15, 0.20, 0.25, 0.20, 0.10, 0.10]

today = datetime(2025, 6, 11)

deals = []
for i in range(n_deals):
    start     = today - timedelta(days=np.random.randint(10, 90))
    deadline  = start + timedelta(days=np.random.randint(30, 120))
    stage     = np.random.choice(stages, p=stage_weights)
    stage_idx = stages.index(stage)
    value     = round(np.random.uniform(0.5, 25.0), 1)  # €M
    win_prob  = round(min(0.95, max(0.05,
                    0.1 + stage_idx * 0.15
                    + np.random.normal(0, 0.1))), 2)
    days_left = (deadline - today).days
    overdue   = days_left < 0
    at_risk   = 0 <= days_left <= 7

    deals.append({
        'DealID':       f'DEAL-{i+1:03d}',
        'Client':       clients[i],
        'Service':      np.random.choice(services),
        'Stage':        stage,
        'StageIndex':   stage_idx,
        'Value_M€':     value,
        'WinProb':      win_prob,
        'ExpectedValue': round(value * win_prob, 2),
        'StartDate':    start.strftime('%Y-%m-%d'),
        'Deadline':     deadline.strftime('%Y-%m-%d'),
        'DaysLeft':     days_left,
        'Overdue':      overdue,
        'AtRisk':       at_risk,
        'LeadPartner':  f'Partner-{np.random.randint(1,8):02d}',
        'TeamSize':     np.random.randint(3, 12),
        'Priority':     np.random.choice(['High','Medium','Low'],
                                          p=[0.30, 0.45, 0.25]),
    })

df = pd.DataFrame(deals)

# ── 2. Pipeline Summary ─────────────────────────────────────────
print("\n[1] PIPELINE SUMMARY")
print(f"    Active deals:          {len(df):>5}")
print(f"    Total pipeline value:  €{df['Value_M€'].sum():>7.1f}M")
print(f"    Expected value (prob): €{df['ExpectedValue'].sum():>7.1f}M")
print(f"    Overdue deals:         {df['Overdue'].sum():>5}  ← ACTION REQUIRED")
print(f"    At-risk (≤7 days):     {df['AtRisk'].sum():>5}  ← MONITOR")
print(f"    High priority deals:   {(df['Priority']=='High').sum():>5}")

# ── 3. Stage breakdown ──────────────────────────────────────────
print("\n[2] STAGE BREAKDOWN")
stage_summary = df.groupby('Stage').agg(
    Deals    =('DealID','count'),
    Value    =('Value_M€','sum'),
    AvgProb  =('WinProb','mean'),
    Overdue  =('Overdue','sum')
).reindex(stages).reset_index()
stage_summary = stage_summary.fillna(0)

print(f"  {'Stage':<25} {'Deals':>6} {'Value (€M)':>11} {'Avg Win%':>9} {'Overdue':>8}")
print("  " + "-"*63)
stage_summary = stage_summary.fillna(0)
for _, r in stage_summary.iterrows():
    print(f"  {r['Stage']:<25} {int(r['Deals']):>6} "
          f"€{r['Value']:>9.1f}M {r['AvgProb']*100:>8.0f}%  {int(r['Overdue']):>7}")

# ── 4. Risk Register ────────────────────────────────────────────
print("\n[3] RISK REGISTER — Deals requiring attention")
at_risk_df = df[df['Overdue'] | df['AtRisk']].sort_values('DaysLeft')
if len(at_risk_df) > 0:
    print(f"  {'DealID':<10} {'Client':<22} {'Stage':<22} {'Days Left':>10} {'Value':>8} {'Status':>10}")
    print("  " + "-"*86)
    for _, r in at_risk_df.iterrows():
        status = "OVERDUE" if r['Overdue'] else "AT RISK"
        print(f"  {r['DealID']:<10} {r['Client']:<22} {r['Stage']:<22} "
              f"{r['DaysLeft']:>10} €{r['Value_M€']:>6.1f}M {status:>10}")

# ── 5. Milestone plan for top deal ─────────────────────────────
print("\n[4] MILESTONE PLAN — Top deal by expected value")
top = df.nlargest(1, 'ExpectedValue').iloc[0]
print(f"    Deal: {top['DealID']} | {top['Client']} | €{top['Value_M€']}M | "
      f"Win prob: {top['WinProb']*100:.0f}%")

milestones = [
    ('Qualification complete',   0),
    ('Win Strategy session',     7),
    ('Solution design sign-off', 21),
    ('Pricing model finalised',  35),
    ('Draft proposal review',    42),
    ('Legal & compliance check', 49),
    ('Final proposal approval',  56),
    ('Client submission',        63),
]
deal_start = datetime.strptime(top['StartDate'], '%Y-%m-%d')
print(f"\n  {'Milestone':<35} {'Target Date':>12} {'Status':>10}")
print("  " + "-"*60)
for name, offset in milestones:
    target = deal_start + timedelta(days=offset)
    status = "✓ Done" if target < today else ("→ Active" if (target-today).days <= 7 else "Upcoming")
    print(f"  {name:<35} {target.strftime('%d %b %Y'):>12} {status:>10}")

# ── 6. Visualisation ────────────────────────────────────────────
fig, axes = plt.subplots(2, 2, figsize=(15, 10))
fig.suptitle('Bid Management Pipeline Dashboard', fontsize=14,
             fontweight='bold', color=NAVY)

# Pipeline funnel by stage
ax = axes[0, 0]
stage_vals = stage_summary['Value'].fillna(0)
colors_funnel = [NAVY, STEEL, TEAL, AMBER, CORAL, GREEN]
bars = ax.barh(stage_summary['Stage'], stage_vals,
               color=colors_funnel, edgecolor='white', linewidth=1.2)
ax.set_title('Pipeline Value by Stage (€M)', color=NAVY, fontweight='bold')
ax.set_xlabel('Total Value (€M)')
for bar, v in zip(bars, stage_vals):
    if v > 0:
        ax.text(v + 0.3, bar.get_y() + bar.get_height()/2,
                f'€{v:.1f}M', va='center', fontsize=9, color=MUTED)

# Win probability distribution
ax = axes[0, 1]
ax.hist(df['WinProb']*100, bins=15, color=TEAL, edgecolor='white', alpha=0.85)
ax.axvline(df['WinProb'].mean()*100, color=CORAL, linestyle='--', lw=2,
           label=f"Mean: {df['WinProb'].mean()*100:.0f}%")
ax.set_title('Win Probability Distribution', color=NAVY, fontweight='bold')
ax.set_xlabel('Win Probability (%)'); ax.set_ylabel('Number of Deals')
ax.legend()

# Timeline: deals by deadline (Gantt-style overview)
ax = axes[1, 0]
priority_colors = {'High': CORAL, 'Medium': AMBER, 'Low': GREEN}
df_sorted = df.sort_values('DaysLeft')
for idx, (_, row) in enumerate(df_sorted.head(12).iterrows()):
    color = priority_colors[row['Priority']]
    ax.barh(idx, max(1, row['DaysLeft']), left=0,
            color=color, alpha=0.8, edgecolor='white', height=0.6)
    ax.text(max(1, row['DaysLeft']) + 0.5, idx,
            row['Client'][:18], va='center', fontsize=7.5, color=MUTED)
ax.axvline(0, color=CORAL, linestyle='--', lw=1.5, label='Today')
ax.set_title('Days to Deadline — Top 12 Deals', color=NAVY, fontweight='bold')
ax.set_xlabel('Days Remaining')
ax.set_yticks([]); ax.legend(fontsize=8)
patches = [mpatches.Patch(color=c, label=l)
           for l, c in priority_colors.items()]
ax.legend(handles=patches, fontsize=8, loc='lower right')

# Service mix
ax = axes[1, 1]
svc = df.groupby('Service')['Value_M€'].sum().sort_values(ascending=True)
svc.plot(kind='barh', ax=ax, color=STEEL, edgecolor='white')
ax.set_title('Pipeline Value by Service Line (€M)', color=NAVY, fontweight='bold')
ax.set_xlabel('Total Value (€M)')
ax.tick_params(axis='y', labelsize=8)

plt.tight_layout()
plt.savefig('bid_pipeline_dashboard.png', dpi=150, bbox_inches='tight')
plt.close()
print("\n[5] Dashboard saved → bid_pipeline_dashboard.png")

# ── 7. Export ────────────────────────────────────────────────────
df.to_csv('bid_pipeline_report.csv', index=False)
print("[6] Full pipeline exported → bid_pipeline_report.csv")

print("\n" + "="*65)
print("  EXECUTIVE SUMMARY")
print("="*65)
print(f"  Active bids:           {len(df)}")
print(f"  Total pipeline:        €{df['Value_M€'].sum():.1f}M")
print(f"  Weighted pipeline:     €{df['ExpectedValue'].sum():.1f}M")
print(f"  Deals needing action:  {df['Overdue'].sum() + df['AtRisk'].sum()}")
print(f"  Avg team size:         {df['TeamSize'].mean():.1f} people")
print("="*65)

"""
Script to generate figures for the onboarding A/B test analysis.
This runs the key analysis code from the notebook to create visualizations.
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from scipy import stats
import os

# Create figures directory if it doesn't exist
os.makedirs('figures', exist_ok=True)

# Set style
sns.set_style('whitegrid')
plt.rcParams['figure.figsize'] = (10, 6)

# Load data
print("Loading experiment data...")
df = pd.read_csv('data/experiment.csv')
df['signup_date'] = pd.to_datetime(df['signup_date'])
df['signup_week'] = df['signup_date'].dt.isocalendar().week

print(f"Loaded {len(df):,} user records")

# Calculate key metrics
control_data = df[df['treatment_group'] == 'control']['retained_7d']
treatment_data = df[df['treatment_group'] == 'treatment']['retained_7d']

p_control = control_data.mean()
p_treatment = treatment_data.mean()
absolute_lift = p_treatment - p_control

print(f"\n7-day Retention:")
print(f"  Control: {p_control*100:.1f}%")
print(f"  Treatment: {p_treatment*100:.1f}%")
print(f"  Lift: {absolute_lift*100:+.1f} pp")

# Statistical test
n_control = len(control_data)
n_treatment = len(treatment_data)
p_pooled = (control_data.sum() + treatment_data.sum()) / (n_control + n_treatment)
se = np.sqrt(p_pooled * (1 - p_pooled) * (1/n_control + 1/n_treatment))
z_stat = (p_treatment - p_control) / se
p_value = 2 * (1 - stats.norm.cdf(abs(z_stat)))

print(f"\nStatistical test: z={z_stat:.3f}, p={p_value:.4f}")

# Figure 1: Randomization Check
print("\nGenerating Figure 1: Randomization Check...")
temporal_check = df.groupby(['signup_week', 'treatment_group']).size().unstack(fill_value=0)
fig, ax = plt.subplots(figsize=(10, 5))
temporal_check.plot(kind='bar', ax=ax, color=['#3498db', '#2ecc71'], alpha=0.7, edgecolor='black')
ax.set_title('User Distribution Over Time by Treatment Group', fontsize=14, fontweight='bold')
ax.set_xlabel('Signup Week')
ax.set_ylabel('Number of Users')
ax.legend(title='Group', labels=['Control', 'Treatment'])
plt.tight_layout()
plt.savefig('figures/randomization_check.png', dpi=300, bbox_inches='tight')
plt.close()
print("  [OK] Saved: figures/randomization_check.png")

# Figure 2: Retention Comparison
print("Generating Figure 2: Retention Comparison...")
fig, ax = plt.subplots(figsize=(8, 6))

groups = ['Control', 'Treatment']
rates = [p_control * 100, p_treatment * 100]
colors = ['#3498db', '#2ecc71']

bars = ax.bar(groups, rates, color=colors, alpha=0.7, edgecolor='black')
ax.set_ylabel('7-Day Retention Rate (%)', fontsize=12)
ax.set_title('7-Day Retention: Control vs Treatment', fontsize=14, fontweight='bold')
ax.set_ylim(0, max(rates) * 1.2)

# Add value labels
for bar, rate in zip(bars, rates):
    height = bar.get_height()
    ax.text(bar.get_x() + bar.get_width()/2., height,
            f'{rate:.1f}%',
            ha='center', va='bottom', fontsize=12, fontweight='bold')

# Add lift annotation
ax.annotate(f'+{absolute_lift*100:.1f} pp\\n(p={p_value:.3f})',
            xy=(1, p_treatment * 100), xytext=(0.5, max(rates) * 1.1),
            ha='center', fontsize=11,
            bbox=dict(boxstyle='round,pad=0.5', facecolor='yellow', alpha=0.3),
            arrowprops=dict(arrowstyle='->', connectionstyle='arc3,rad=0', lw=1.5))

plt.tight_layout()
plt.savefig('figures/retention_comparison.png', dpi=300, bbox_inches='tight')
plt.close()
print("  [OK] Saved: figures/retention_comparison.png")

# Figure 3: Secondary Metrics
print("Generating Figure 3: Secondary Metrics...")
fig, axes = plt.subplots(1, 2, figsize=(14, 5))

# Sessions distribution
ax1 = axes[0]
box_data = [df[df['treatment_group'] == 'control']['sessions_7d'],
            df[df['treatment_group'] == 'treatment']['sessions_7d']]
bp = ax1.boxplot(box_data, labels=['Control', 'Treatment'], patch_artist=True)
for patch, color in zip(bp['boxes'], ['#3498db', '#2ecc71']):
    patch.set_facecolor(color)
    patch.set_alpha(0.7)
ax1.set_title('Session Count Distribution (Days 1-7)', fontsize=12, fontweight='bold')
ax1.set_ylabel('Number of Sessions')
ax1.grid(True, alpha=0.3)

# Feature adoption
ax2 = axes[1]
p1 = df[df['treatment_group'] == 'control']['feature_adopted'].mean()
p2 = df[df['treatment_group'] == 'treatment']['feature_adopted'].mean()
adoption_pcts = [p1 * 100, p2 * 100]
bars = ax2.bar(['Control', 'Treatment'], adoption_pcts, color=['#3498db', '#2ecc71'], alpha=0.7, edgecolor='black')
ax2.set_ylabel('Feature Adoption Rate (%)')
ax2.set_title('Feature Adoption: Control vs Treatment', fontsize=12, fontweight='bold')
ax2.set_ylim(0, max(adoption_pcts) * 1.2)

for bar, pct in zip(bars, adoption_pcts):
    height = bar.get_height()
    ax2.text(bar.get_x() + bar.get_width()/2., height,
             f'{pct:.1f}%',
             ha='center', va='bottom', fontsize=11, fontweight='bold')

plt.tight_layout()
plt.savefig('figures/secondary_metrics.png', dpi=300, bbox_inches='tight')
plt.close()
print("  [OK] Saved: figures/secondary_metrics.png")

# Figure 4: Guardrail Metrics
print("Generating Figure 4: Guardrail Metrics...")
fig, axes = plt.subplots(1, 3, figsize=(16, 5))

# Completion rate
ax1 = axes[0]
completion_by_group = df.groupby('treatment_group')['onboarding_completed'].mean() * 100
completion_values = [completion_by_group['control'], completion_by_group['treatment']]
bars1 = ax1.bar(['Control', 'Treatment'], completion_values, color=['#3498db', '#2ecc71'], alpha=0.7, edgecolor='black')
ax1.set_ylabel('Completion Rate (%)')
ax1.set_title('Onboarding Completion Rate', fontsize=11, fontweight='bold')
ax1.set_ylim(0, 100)
for bar, val in zip(bars1, completion_values):
    ax1.text(bar.get_x() + bar.get_width()/2., bar.get_height(),
             f'{val:.1f}%', ha='center', va='bottom', fontsize=10)

# Completion time
ax2 = axes[1]
time_data = [df[df['treatment_group'] == 'control']['completion_time_minutes'],
             df[df['treatment_group'] == 'treatment']['completion_time_minutes']]
bp2 = ax2.boxplot(time_data, labels=['Control', 'Treatment'], patch_artist=True)
for patch, color in zip(bp2['boxes'], ['#3498db', '#2ecc71']):
    patch.set_facecolor(color)
    patch.set_alpha(0.7)
ax2.set_title('Completion Time Distribution', fontsize=11, fontweight='bold')
ax2.set_ylabel('Time (minutes)')
ax2.grid(True, alpha=0.3)

# Day 1 dropout
ax3 = axes[2]
dropout_by_group = df.groupby('treatment_group')['day1_dropout'].mean() * 100
dropout_values = [dropout_by_group['control'], dropout_by_group['treatment']]
bars3 = ax3.bar(['Control', 'Treatment'], dropout_values, color=['#e74c3c', '#95a5a6'], alpha=0.7, edgecolor='black')
ax3.set_ylabel('Drop-off Rate (%)')
ax3.set_title('Day 1 Drop-off Rate', fontsize=11, fontweight='bold')
ax3.set_ylim(0, max(dropout_values) * 1.3)
for bar, val in zip(bars3, dropout_values):
    ax3.text(bar.get_x() + bar.get_width()/2., bar.get_height(),
             f'{val:.1f}%', ha='center', va='bottom', fontsize=10)

plt.tight_layout()
plt.savefig('figures/guardrail_metrics.png', dpi=300, bbox_inches='tight')
plt.close()
print("  [OK] Saved: figures/guardrail_metrics.png")

print("\n[SUCCESS] All figures generated successfully!")
print("\nFigures saved to:")
print("  - figures/randomization_check.png")
print("  - figures/retention_comparison.png")
print("  - figures/secondary_metrics.png")
print("  - figures/guardrail_metrics.png")

"""
Generate simulated experiment data for onboarding A/B test.

Simulates a realistic SaaS product experiment where:
- Treatment: New onboarding flow
- Control: Original onboarding flow
- Effect: ~3.5% absolute lift in 7-day retention
"""

import numpy as np
import pandas as pd
from datetime import datetime, timedelta

# Set seed for reproducibility
np.random.seed(42)

# Experiment parameters
N_USERS = 5000
EXPERIMENT_START = datetime(2024, 10, 1)
EXPERIMENT_DAYS = 14

# Treatment effect sizes
RETENTION_CONTROL = 0.35
RETENTION_TREATMENT = 0.385  # 3.5% absolute lift

# Generate user data
user_ids = [f"user_{i:05d}" for i in range(N_USERS)]

# Random assignment (50/50 split)
treatment_group = np.random.choice(['control', 'treatment'], size=N_USERS, p=[0.5, 0.5])

# Signup dates (uniformly distributed across experiment window)
signup_dates = [
    EXPERIMENT_START + timedelta(days=int(np.random.uniform(0, EXPERIMENT_DAYS)))
    for _ in range(N_USERS)
]

# Primary metric: 7-day retention (influenced by treatment)
retention_probs = np.where(
    treatment_group == 'treatment',
    RETENTION_TREATMENT,
    RETENTION_CONTROL
)
retained_7d = np.random.binomial(1, retention_probs)

# Onboarding completion (treatment has slightly higher completion)
completion_probs = np.where(
    treatment_group == 'treatment',
    0.88,  # New flow: clearer, higher completion
    0.85   # Old flow: baseline
)
onboarding_completed = np.random.binomial(1, completion_probs)

# Time to complete onboarding (treatment is slightly faster)
completion_time_base = np.where(
    treatment_group == 'treatment',
    np.random.gamma(3, 2, N_USERS),  # Faster: mean ~6 min
    np.random.gamma(4, 2, N_USERS)   # Slower: mean ~8 min
)
# Add noise and cap at reasonable values
completion_time = np.clip(completion_time_base, 1, 30).round(1)

# Session count in first 7 days (correlated with retention)
session_base = np.where(
    retained_7d == 1,
    np.random.poisson(5, N_USERS),   # Retained users: more sessions
    np.random.poisson(1.5, N_USERS)  # Churned users: fewer sessions
)
session_count = np.clip(session_base, 0, 25)

# Feature adoption (binary - used key features)
# Correlated with both retention and treatment
adoption_probs = (
    0.2 +  # Base rate
    0.25 * retained_7d +  # Retained users more likely
    0.05 * (treatment_group == 'treatment')  # Treatment has slight boost
)
feature_adopted = np.random.binomial(1, adoption_probs)

# Day 1 drop-off (inverse of engagement)
# Treatment should have slightly lower drop-off
dropout_probs = np.where(
    treatment_group == 'treatment',
    0.15,  # Better onboarding: lower dropout
    0.18   # Baseline dropout
)
day1_dropout = np.random.binomial(1, dropout_probs)

# Create DataFrame
df = pd.DataFrame({
    'user_id': user_ids,
    'signup_date': signup_dates,
    'treatment_group': treatment_group,
    'onboarding_completed': onboarding_completed,
    'completion_time_minutes': completion_time,
    'day1_dropout': day1_dropout,
    'retained_7d': retained_7d,
    'sessions_7d': session_count,
    'feature_adopted': feature_adopted
})

# Sort by signup date
df = df.sort_values('signup_date').reset_index(drop=True)

# Save to CSV
output_path = 'data/experiment.csv'
df.to_csv(output_path, index=False)

print(f"Generated {N_USERS} user records")
print(f"\nData saved to: {output_path}")
print(f"\nQuick summary:")
print(f"  Control group: {(treatment_group == 'control').sum()} users")
print(f"  Treatment group: {(treatment_group == 'treatment').sum()} users")
print(f"\n7-day retention:")
print(f"  Control: {retained_7d[treatment_group == 'control'].mean():.3f}")
print(f"  Treatment: {retained_7d[treatment_group == 'treatment'].mean():.3f}")
print(f"  Absolute lift: {retained_7d[treatment_group == 'treatment'].mean() - retained_7d[treatment_group == 'control'].mean():.3f}")

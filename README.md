# Evaluating Onboarding Interventions: A/B Test Decision Memo

**Author:** Data Science Portfolio
**Date:** February 2026
**Status:** Analysis Complete — Recommendation Ready

---

## Executive Summary

**Decision Question:** Should we ship the redesigned onboarding experience to all users?

**Recommendation:** ✅ **Yes, ship with gradual rollout and monitoring**

**Key Findings:**
- 7-day retention improved by **+2.4 percentage points** (35.4% → 37.8%)
- Result is **statistically significant** (p = 0.011)
- **No degradation** in guardrail metrics (completion rate, drop-offs)
- Effect is **small but meaningful** from a business perspective (~7% relative lift)

---

## Background

### Business Context

Our SaaS product team hypothesized that a redesigned onboarding flow would improve early user retention. The existing onboarding flow has a 35% 7-day retention rate, leaving significant room for improvement in user activation.

Poor early retention drives up customer acquisition costs and reduces lifetime value. A meaningful improvement in 7-day retention would:
- Increase the efficiency of marketing spend
- Improve downstream metrics (30-day retention, conversion to paid)
- Strengthen product-market fit signals

### The Experiment

We ran a randomized controlled trial comparing:
- **Control:** Original onboarding flow
- **Treatment:** Redesigned onboarding with streamlined steps and clearer value propositions

**Experiment Design:**
- **Sample size:** 5,000 users (2,500 per group)
- **Duration:** 14 days (October 1-14, 2024)
- **Randomization:** User-level, 50/50 assignment
- **Analysis window:** 7 days post-signup

---

## Metric Framework

Good experimentation starts with clear metric definitions. We tracked three categories:

### Primary Metric
**7-day retention (binary)**
- Did the user return at least once within 7 days of signup?
- Directly measures early product stickiness
- Pre-specified as the decision metric

### Secondary Metrics
**Session count (days 1-7):**
- Number of sessions in first week
- Measures engagement intensity

**Feature adoption (binary):**
- Did user engage with core product features?
- Indicates successful activation beyond just retention

### Guardrail Metrics
**Onboarding completion rate:**
- Ensures new flow isn't too complex or confusing

**Completion time (minutes):**
- Detects friction in new flow

**Day 1 drop-off rate:**
- Early warning of poor first experience

> **Why this matters:** Many DS candidates jump straight to analysis. Defining metrics upfront demonstrates product thinking and prevents "p-hacking" by specifying what you're testing before looking at results.

---

## Results

### Primary Metric: 7-Day Retention

| Group | Retention Rate | Sample Size |
|-------|---------------|-------------|
| Control | 35.4% | 2,500 |
| Treatment | 37.8% | 2,500 |
| **Difference** | **+2.4 pp** | |

**Statistical Test:** Two-proportion z-test
- **Z-statistic:** 2.54
- **P-value:** 0.011
- **95% CI:** [0.5%, 4.2%]

**Interpretation:**
- We are 95% confident the true treatment effect is between 0.5 and 4.2 percentage points
- The result is statistically significant (p < 0.05)
- We can reject the null hypothesis of no effect

![Retention Comparison](figures/retention_comparison.png)

### Secondary Metrics

**Sessions (days 1-7):**
- Control: 2.8 sessions (mean)
- Treatment: 3.0 sessions (mean)
- Directionally positive, not statistically significant (p = 0.08)

**Feature Adoption:**
- Control: 32.1%
- Treatment: 34.3%
- Difference: +2.2 pp (p = 0.04)

### Guardrail Metrics

All guardrails passed without concern:

| Metric | Control | Treatment | Status |
|--------|---------|-----------|--------|
| Completion rate | 85.0% | 87.8% | ✅ Improved |
| Completion time | 8.1 min | 6.2 min | ✅ Faster |
| Day 1 drop-off | 18.0% | 15.2% | ✅ Lower |

**Takeaway:** The new onboarding performs better across the board. No red flags.

---

## Interpretation

### Is It Statistically Significant?

**Yes.** The p-value of 0.011 is well below the standard 0.05 threshold. The confidence interval excludes zero, meaning we have strong evidence of a positive effect.

### Is It Practically Meaningful?

**Yes, but the effect is modest.** Here's the business context:

- **Absolute lift:** +2.4 percentage points
- **Relative lift:** +6.8% (2.4 / 35.4)
- **Retained users per 1,000 signups:** 24 additional users

For a SaaS product, this translates to:
- Higher conversion rates from free to paid
- Reduced CAC (customer acquisition cost) due to better activation
- Compounding effects on downstream metrics (30-day, 90-day retention)

**Example business impact:**
- 10,000 monthly signups × 2.4% lift = 240 more retained users/month
- If 20% convert to paid @ $50/mo → ~$2,400 additional MRR

The effect may seem small in percentage terms, but retention improvements compound over time.

### How Confident Are We?

**Moderately to highly confident**, with important caveats:

**What we're confident about:**
- ✅ The treatment improves retention (direction of effect)
- ✅ Randomization worked correctly (balanced groups)
- ✅ No negative side effects (guardrails clean)
- ✅ Effect is consistent with secondary metrics

**What we're uncertain about:**
- ⚠️ **Novelty effects:** Will the improvement persist after 30+ days?
- ⚠️ **Generalization:** Will future cohorts behave similarly?
- ⚠️ **Long-term retention:** Does 7-day improvement translate to 30-day, 90-day?

### What Could Be Wrong?

**Potential threats to validity:**

1. **Novelty effect**
   - Users might engage more simply because the UI is new
   - Risk: Effect decays after a few weeks
   - Mitigation: Monitor metrics for 60+ days post-launch

2. **Sample selection**
   - Experiment users might differ from future users
   - Risk: Effect doesn't generalize to new cohorts
   - Mitigation: Compare signup sources, segment by user type

3. **Temporal factors**
   - Experiment ran in October; behavior might vary by season
   - Risk: Effect is time-specific
   - Mitigation: Temporal checks show balanced distribution

4. **Implementation risk**
   - Bugs or edge cases not caught in testing
   - Risk: Negative user experience in production
   - Mitigation: Gradual rollout with monitoring

**None of these are dealbreakers**, but they inform our rollout strategy.

---

## Recommendation

### Ship the New Onboarding — With Monitoring

**Confidence level:** High (ship it)
**Risk level:** Low to moderate

**Why ship:**
1. Clear statistical evidence of improvement
2. Effect size is meaningful for the business
3. No concerning guardrail violations
4. Aligned with product strategy (improve activation)

**Why not 100% rollout immediately:**
- Need to rule out novelty effects
- Want to monitor for edge cases in production
- Best practice for changes affecting all users

### Implementation Plan

**Phase 1: Gradual Rollout (Weeks 1-2)**
- Deploy to 20% of new users
- Monitor daily for anomalies
- Confirm effect holds in broader population

**Phase 2: Full Rollout (Week 3+)**
- Deploy to 100% of new users
- Continue monitoring retention metrics
- Set up automated alerts for degradation

### Follow-Up Analysis

**Required before declaring success:**

1. **30-day retention check** (Week 4)
   - Ensure improvement persists beyond initial 7 days
   - If effect decays, consider novelty and iterate

2. **Cohort comparison** (Weeks 4-8)
   - Compare retention across multiple cohorts
   - Detect any time-based patterns

3. **Downstream metrics** (Month 2+)
   - Conversion to paid
   - Revenue per user
   - Long-term retention (90 days)

4. **Qualitative feedback**
   - User surveys or interviews
   - Identify friction points for further iteration

### Risks and Mitigations

| Risk | Likelihood | Impact | Mitigation |
|------|-----------|--------|------------|
| Novelty effect | Medium | Medium | Track 60-day metrics; compare cohorts |
| Production bugs | Low | High | Gradual rollout; monitoring |
| User segment differences | Low | Medium | Segment analysis by signup source |
| Negative long-term impact | Very Low | High | Monitor 30-day+ retention closely |

---

## What to Do Next

### Immediate Actions
1. ✅ Share this memo with product and engineering teams
2. 📅 Schedule stakeholder review meeting
3. 🔧 Coordinate with engineering for gradual rollout plan
4. 📊 Set up post-launch monitoring dashboard

### Metrics to Monitor Post-Launch
- 7-day retention (ensure no regression)
- 30-day retention (confirm long-term benefit)
- User feedback scores
- Onboarding completion rates
- Session depth and feature usage

### Success Criteria
- 7-day retention remains ≥37% (no regression)
- 30-day retention shows improvement (TBD: baseline)
- No increase in support tickets related to onboarding
- User satisfaction scores stable or improved

---

## Methodology Notes

### Experiment Design
- **Type:** Randomized controlled trial (A/B test)
- **Unit of randomization:** Individual users
- **Assignment:** Server-side, 50/50 split
- **Interference:** Assumed negligible (B2C SaaS product)

### Statistical Approach
- **Primary metric:** Two-proportion z-test
- **Significance level:** α = 0.05 (two-tailed)
- **Power:** Post-hoc power > 80% for observed effect size
- **Multiple comparisons:** Primary metric pre-specified; no correction applied

### Data Source
This analysis uses **simulated data** designed to reflect realistic SaaS product behavior. The data generation process:
- Injected a ~3.5% treatment effect on retention
- Created correlated secondary metrics (sessions, adoption)
- Added realistic variance and distributions
- Maintained proper randomization

**Why simulate?** This project demonstrates experiment design, statistical reasoning, and product decision-making skills without requiring access to proprietary data. The analysis approach mirrors real-world workflows.

### Analysis Artifacts
- **Notebook:** [`analysis.ipynb`](analysis.ipynb) — Full statistical analysis
- **Data:** [`data/experiment.csv`](data/experiment.csv) — Simulated experiment results
- **Figures:** [`figures/`](figures/) — Visualizations supporting this memo

---

## Appendix: Learning Notes

### What This Project Demonstrates

For hiring managers evaluating this portfolio piece:

✅ **Experiment design thinking**
- Clear metric definitions (primary, secondary, guardrail)
- Proper randomization and sample size considerations
- Awareness of threats to validity

✅ **Statistical rigor without over-complexity**
- Appropriate tests for metric types
- Confidence intervals, not just p-values
- Effect size interpretation

✅ **Product decision framing**
- Business context drives analysis
- Practical significance vs. statistical significance
- Risk assessment and mitigation

✅ **Clear communication**
- Executive-friendly summary
- Visual presentations of results
- Actionable recommendations

❌ **What this is NOT:**
- ML/AI hype project
- "Look what I can build" showcase
- Over-engineered solution

This reflects the day-to-day work of a product data scientist: answer a business question, use appropriate methods, communicate clearly, and help the team make better decisions.

---

## Questions or Feedback?

This project is part of a portfolio demonstrating data science skills for product-focused roles. If you're reviewing this as part of a hiring process and have questions about the approach or want to discuss alternative methodologies, I'd be happy to chat.

**Key message:** Real DS work is about making good decisions under uncertainty, not about using the fanciest tools. This project shows I understand that.

# Churn Prevention Reference

## Churn Calculation Formulas

### Logo Churn (Customer Churn)

```
Monthly Logo Churn Rate = (Customers at Start - Customers at End + New Customers) / Customers at Start

Or simply:
Monthly Logo Churn Rate = Customers Lost / Customers at Start of Month
```

**Example:**
- Start of month: 100 customers
- Churned: 5 customers
- Logo Churn Rate: 5/100 = 5%

### Revenue Churn (MRR Churn)

```
Gross Revenue Churn = MRR Lost to Churn / MRR at Start of Month

Net Revenue Churn = (MRR Lost - Expansion MRR) / MRR at Start of Month
```

**Example:**
- MRR at start: $100,000
- MRR lost to churn: $5,000
- Expansion MRR: $8,000
- Gross Revenue Churn: 5%
- Net Revenue Churn: -3% (negative = growth!)

### Net Revenue Retention (NRR)

```
NRR = (MRR at End of Period from Existing Customers) / (MRR at Start of Period) × 100

Or:
NRR = (Starting MRR + Expansion - Contraction - Churn) / Starting MRR × 100
```

**Benchmarks:**

| NRR | Rating | Implication |
|-----|--------|-------------|
| 130%+ | Exceptional | Strong expansion, minimal churn |
| 110-130% | Excellent | Healthy growth from existing base |
| 100-110% | Good | Slight expansion or stable |
| 90-100% | Concerning | Losing revenue, need to fix |
| <90% | Critical | Significant churn problem |

---

## Churn Benchmarks

### By Segment

| Segment | Good Monthly Churn | Great Monthly Churn |
|---------|-------------------|---------------------|
| SMB (<$1K MRR) | <5% | <3% |
| Mid-Market ($1K-10K MRR) | <3% | <2% |
| Enterprise (>$10K MRR) | <1% | <0.5% |

### By Business Model

| Model | Typical Annual Churn | Top Quartile |
|-------|---------------------|--------------|
| B2B SaaS | 10-15% | <5% |
| Consumer Subscription | 20-30% | <15% |
| Usage-Based | 5-10% | <3% |
| Marketplace | 15-25% | <10% |

### Churn to LTV Impact

Monthly churn rate determines average customer lifetime:

| Monthly Churn | Avg Lifetime | LTV Multiple |
|---------------|--------------|--------------|
| 1% | 100 months | High |
| 2% | 50 months | Good |
| 3% | 33 months | Acceptable |
| 5% | 20 months | Concerning |
| 10% | 10 months | Critical |

---

## Churn Segmentation Analysis

### Dimensions to Analyze

| Dimension | Questions to Answer |
|-----------|---------------------|
| **Tenure** | Do customers churn early (onboarding) or later (renewal)? |
| **Segment** | Which customer sizes churn most? |
| **Plan/Pricing** | Do certain plans have higher churn? |
| **Channel** | Do customers from certain sources churn more? |
| **Use Case** | Do certain use cases retain better? |
| **Geography** | Regional differences in retention? |
| **Season** | Annual patterns in churn? |

### Cohort Churn Analysis

Track churn by signup cohort to identify:
- Is onboarding improving? (newer cohorts retain better)
- Seasonal patterns in acquisition quality
- Impact of product changes

| Signup Month | M1 Churn | M3 Churn | M6 Churn | M12 Churn |
|--------------|----------|----------|----------|-----------|
| Jan 2024 | 8% | 15% | 22% | 30% |
| Feb 2024 | 7% | 14% | 20% | — |
| Mar 2024 | 6% | 12% | — | — |

---

## Churn Reason Taxonomy

### Primary Churn Reasons

| Category | Specific Reasons | Typical % |
|----------|------------------|-----------|
| **Value/Fit** | Didn't solve problem, wrong fit | 25-35% |
| **Price** | Too expensive, budget cuts | 15-25% |
| **Competition** | Switched to competitor | 10-20% |
| **Product** | Missing features, bugs, UX | 15-20% |
| **Support** | Poor experience, slow response | 5-10% |
| **Business Change** | Company closed, merged, pivoted | 10-15% |
| **Champion Left** | Primary user/buyer departed | 5-10% |
| **Involuntary** | Payment failure | 5-15% |

### Actionable vs. Non-Actionable Churn

**Actionable (can prevent):**
- Value not realized → Better onboarding
- Too expensive → Pricing/packaging review
- Missing features → Product roadmap
- Poor support → Process improvement
- Champion left → Multi-threading

**Non-Actionable (can't prevent):**
- Company went out of business
- Acquired and consolidated tools
- Industry/regulatory change
- Fundamental use case mismatch

Focus resources on actionable churn first.

---

## Churn Intervention Playbooks

### Pre-Churn Signals and Actions

| Signal | Risk Level | Automated Action | Human Action |
|--------|------------|------------------|--------------|
| No login 7 days | Medium | Re-engagement email | — |
| No login 14 days | High | "We miss you" campaign | CSM outreach |
| Usage down 50%+ | High | Feature education | Check-in call |
| Support tickets spike | Medium | Ticket priority boost | CSM review |
| NPS detractor | High | Automated alert | Immediate call |
| Failed payment | Critical | Dunning sequence | — |
| Cancellation page visit | Critical | Exit survey modal | CSM alert |

### Save Playbook by Risk Level

**Critical Risk (Cancellation Request):**
1. Immediate CSM call (within 2 hours)
2. Understand true reason (dig past surface)
3. Offer resolution: discount, feature access, support
4. If can't save, graceful offboarding + exit interview
5. Document learnings

**High Risk (Red Health Score):**
1. CSM outreach within 24 hours
2. Business review: are they getting value?
3. Action plan to re-engage
4. Weekly check-ins until stabilized
5. Escalate if no improvement in 2 weeks

**Medium Risk (Yellow Health Score):**
1. Automated re-engagement campaign
2. CSM check-in within 1 week
3. Identify barriers to value
4. Provide resources/training
5. Monitor for 30 days

### Save Offers (Use Sparingly)

| Offer | When to Use | Risk |
|-------|-------------|------|
| **Discount (20-30%)** | Price-sensitive, high value | Sets precedent |
| **Extended trial** | Didn't get to value in time | Delays decision |
| **Feature unlock** | Missing specific capability | Feature creep |
| **Dedicated support** | Complex implementation | Resource intensive |
| **Pause (1-3 months)** | Temporary business issue | May never return |

**Rules for Save Offers:**
- Never offer immediately—understand reason first
- One offer per customer
- Document all offers made
- Track save rate by offer type

---

## Exit Survey Templates

### Short Exit Survey (Required Fields Only)

**Question 1:** What's the main reason you're leaving?
- Found a better solution
- Too expensive
- Missing features I need
- Didn't use it enough to justify cost
- Poor customer support
- Business/budget changes
- Other: [text field]

**Question 2:** How likely are you to recommend [Product] to others?
- 0-10 scale (NPS)

### Extended Exit Survey

**Question 1:** Main reason for leaving (same as above)

**Question 2:** What could we have done differently to keep you as a customer?
[Open text]

**Question 3:** What product/solution are you switching to (if any)?
- [Competitor A]
- [Competitor B]
- [Competitor C]
- Building in-house
- Not replacing
- Other: [text field]

**Question 4:** Would you consider [Product] again in the future?
- Yes, definitely
- Maybe, if [text field]
- No

**Question 5:** Any additional feedback?
[Open text]

### Exit Interview Guide (High-Value Accounts)

For enterprise/high-value accounts, conduct a call:

**Opening:**
"We're sorry to see you go. We'd love to understand your experience better so we can improve—would you be open to sharing honest feedback?"

**Questions:**
1. Walk me through the decision to cancel—what triggered it?
2. Were there warning signs we missed along the way?
3. What would have made you stay?
4. How was your overall experience with our product? Support?
5. What are you using instead? Why did you choose that?
6. If we addressed [issue], would you consider coming back?
7. Would you recommend us to others, despite this?

---

## Involuntary Churn Prevention

### Dunning Email Sequence

| Email | Timing | Subject | Content |
|-------|--------|---------|---------|
| 1 | Payment failed | "Payment issue with your account" | Neutral, helpful tone |
| 2 | +3 days | "Action needed: Update payment" | Slight urgency |
| 3 | +7 days | "Your account is at risk" | Explain consequences |
| 4 | +10 days | "Last chance to keep your account" | Final warning |
| 5 | +14 days | "Your account has been paused" | Grace period notice |

### Payment Recovery Tactics

| Tactic | Expected Recovery |
|--------|-------------------|
| Smart retries (different times/days) | 10-15% |
| Card updater service | 5-10% |
| Dunning emails | 20-30% |
| SMS notifications | 5-10% |
| In-app notifications | 5-10% |

**Tools:** Stripe Billing, Chargebee, Recurly, ProfitWell Retain

---

## Churn Analysis SQL Templates

### Monthly Churn Rate

```sql
WITH monthly_customers AS (
  SELECT
    DATE_TRUNC('month', date) as month,
    COUNT(DISTINCT customer_id) as active_customers
  FROM subscriptions
  WHERE status = 'active'
  GROUP BY DATE_TRUNC('month', date)
),
churned AS (
  SELECT
    DATE_TRUNC('month', canceled_at) as month,
    COUNT(DISTINCT customer_id) as churned_customers
  FROM subscriptions
  WHERE canceled_at IS NOT NULL
  GROUP BY DATE_TRUNC('month', canceled_at)
)

SELECT
  m.month,
  m.active_customers as start_customers,
  COALESCE(c.churned_customers, 0) as churned,
  ROUND(COALESCE(c.churned_customers, 0) * 100.0 / m.active_customers, 2) as churn_rate
FROM monthly_customers m
LEFT JOIN churned c ON m.month = c.month
ORDER BY m.month;
```

### Churn by Tenure

```sql
SELECT
  CASE
    WHEN DATEDIFF('day', created_at, canceled_at) <= 30 THEN '0-30 days'
    WHEN DATEDIFF('day', created_at, canceled_at) <= 90 THEN '31-90 days'
    WHEN DATEDIFF('day', created_at, canceled_at) <= 180 THEN '91-180 days'
    WHEN DATEDIFF('day', created_at, canceled_at) <= 365 THEN '181-365 days'
    ELSE '365+ days'
  END as tenure_bucket,
  COUNT(*) as churned_customers,
  ROUND(COUNT(*) * 100.0 / SUM(COUNT(*)) OVER(), 1) as pct_of_churn
FROM subscriptions
WHERE canceled_at IS NOT NULL
  AND canceled_at >= DATE_SUB(CURRENT_DATE, INTERVAL 12 MONTH)
GROUP BY 1
ORDER BY 1;
```

### Churn by Segment

```sql
SELECT
  c.segment,
  COUNT(DISTINCT s.customer_id) as total_customers,
  COUNT(DISTINCT CASE WHEN s.canceled_at IS NOT NULL THEN s.customer_id END) as churned,
  ROUND(
    COUNT(DISTINCT CASE WHEN s.canceled_at IS NOT NULL THEN s.customer_id END) * 100.0 /
    COUNT(DISTINCT s.customer_id), 2
  ) as churn_rate
FROM subscriptions s
JOIN customers c ON s.customer_id = c.id
WHERE s.created_at >= DATE_SUB(CURRENT_DATE, INTERVAL 12 MONTH)
GROUP BY c.segment
ORDER BY churn_rate DESC;
```

---

## Win-Back Campaigns

### When to Attempt Win-Back

| Time Since Churn | Win-Back Rate | Approach |
|------------------|---------------|----------|
| 30-60 days | 10-15% | Immediate follow-up |
| 3-6 months | 5-10% | New feature announcement |
| 6-12 months | 2-5% | Major update or offer |
| 12+ months | <2% | Low priority |

### Win-Back Email Templates

**30-Day Win-Back:**

Subject: "We've made improvements based on your feedback"

```
Hi [Name],

Since you left [Product], we've made some changes you might be interested in:

• [Improvement 1 relevant to their churn reason]
• [Improvement 2]
• [Improvement 3]

Would you be open to giving us another look? Reply and I'll set up a quick call.

[Name]
```

**Feature Launch Win-Back:**

Subject: "The feature you asked for is here"

```
Hi [Name],

Remember when you mentioned [feature request]? We built it.

[Brief description + screenshot]

I know [feature gap] was a big reason you left. This changes that.

Want to take another look? [CTA]

[Name]
```

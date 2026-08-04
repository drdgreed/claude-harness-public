# Metrics Frameworks Reference

## AARRR Deep Dive

### Acquisition Metrics

**Core Metrics:**
- **Visitors** — Unique users visiting site/app
- **Signups** — Users who create account
- **CAC (Customer Acquisition Cost)** — Total spend ÷ customers acquired
- **CAC by Channel** — Breakdown by source (organic, paid, referral)

**Channel Attribution:**
- First-touch: Credit to first interaction
- Last-touch: Credit to final interaction before conversion
- Multi-touch: Distribute credit across touchpoints

**Acquisition Health Indicators:**
| Metric | Healthy | Warning |
|--------|---------|---------|
| Organic % of signups | >50% | <20% |
| CAC trend | Stable or decreasing | Increasing >20% QoQ |
| Channel concentration | Top channel <50% | Top channel >80% |

### Activation Metrics

**Defining "Activated":**

Activation = User reaches "aha moment" where they experience core value.

**Finding Your Aha Moment:**
1. Identify retained users (D30+)
2. Find common early behaviors
3. Correlate behaviors with retention
4. The behavior with highest correlation = aha moment

**Examples by Product Type:**

| Product | Aha Moment | Activation Metric |
|---------|------------|-------------------|
| Slack | Sent 2,000 team messages | Teams with 2K+ messages |
| Dropbox | Uploaded first file | Users with 1+ file |
| Facebook | Added 7 friends in 10 days | Users with 7+ friends |
| Zoom | Completed first meeting | Meetings completed |

**Activation Funnel:**
```
Signup → Onboarding Step 1 → Onboarding Step 2 → Aha Moment
  100%        70%                   50%              30%
```

Track drop-off at each step to identify friction.

### Retention Metrics

**Engagement Ratios:**
- **DAU/MAU** — Daily active ÷ Monthly active (stickiness)
  - >25% = Very sticky (social, communication)
  - 10-25% = Moderately sticky (productivity, SaaS)
  - <10% = Low frequency (e-commerce, travel)

- **WAU/MAU** — Weekly active ÷ Monthly active
  - >50% = Weekly habit formed

**Retention by Timeframe:**

| Metric | Calculation | Use Case |
|--------|-------------|----------|
| D1 Retention | Active day 1 ÷ Cohort size | First impression |
| D7 Retention | Active day 7 ÷ Cohort size | Habit formation |
| D30 Retention | Active day 30 ÷ Cohort size | Product-market fit |
| Rolling 7-day | Active in last 7 days ÷ Total users | Current health |

### Revenue Metrics

**Core Revenue Metrics:**

| Metric | Formula | What It Tells You |
|--------|---------|-------------------|
| **MRR** | Sum of monthly recurring revenue | Current scale |
| **ARR** | MRR × 12 | Annual run rate |
| **ARPU** | Revenue ÷ Active users | Revenue efficiency |
| **ARPPU** | Revenue ÷ Paying users | Monetization depth |

**MRR Components:**
```
New MRR + Expansion MRR - Churned MRR - Contraction MRR = Net New MRR
```

**Net Revenue Retention (NRR):**
```
NRR = (Starting MRR + Expansion - Churn - Contraction) ÷ Starting MRR
```

| NRR | Interpretation |
|-----|----------------|
| >120% | Exceptional, growth from existing customers |
| 100-120% | Healthy, expansion offsets churn |
| 90-100% | Acceptable, slight net loss |
| <90% | Leaky bucket, fix retention |

**Conversion Metrics:**
- Free-to-paid conversion rate
- Trial-to-paid conversion rate
- Upgrade rate (tier movement)

### Referral Metrics

**Viral Coefficient (K-factor):**
```
K = Invites per user × Conversion rate of invites
```

| K Value | Interpretation |
|---------|----------------|
| K > 1 | Viral growth (exponential) |
| K = 0.5-1 | Amplified growth |
| K < 0.5 | Referral helps, not viral |

**NPS (Net Promoter Score):**
```
NPS = % Promoters (9-10) - % Detractors (0-6)
```

| NPS | Benchmark |
|-----|-----------|
| >50 | Excellent |
| 30-50 | Good |
| 0-30 | Needs improvement |
| <0 | Critical issues |

**Referral Funnel:**
```
Users → Invited → Signed up → Activated
1000      200        50           25
```
Referral rate = 200/1000 = 20%
Invite conversion = 50/200 = 25%

---

## North Star Selection Guide

### Selection Process

**Step 1: List Candidate Metrics**

Brainstorm metrics that could represent core value:
- What do successful customers do?
- What behavior predicts retention?
- What would we be proud to show investors?

**Step 2: Score Against Criteria**

| Criterion | Weight | Score each metric 1-5 |
|-----------|--------|----------------------|
| Measures customer value | 30% | Does improvement = happier customers? |
| Leading indicator | 25% | Does it predict future revenue? |
| Actionable | 25% | Can teams influence it directly? |
| Simple to understand | 20% | Can you explain in one sentence? |

**Step 3: Validate with Data**

- Correlate candidate metrics with retention
- Check for gaming potential
- Ensure data is available/reliable

### North Star by Business Model

**B2B SaaS:**
| Option | When to Use |
|--------|-------------|
| Weekly Active Users | Engagement-driven (Slack, Figma) |
| Tasks/Actions Completed | Workflow product (Asana, Linear) |
| Queries/API Calls | Platform/infrastructure (Stripe, Twilio) |

**Marketplace:**
| Option | When to Use |
|--------|-------------|
| Transactions Completed | Transaction-based (Uber, Airbnb) |
| GMV | Volume matters (eBay) |
| Repeat Transaction Rate | Retention focus |

**Consumer Subscription:**
| Option | When to Use |
|--------|-------------|
| Weekly Active Subscribers | Content consumption (Netflix, Spotify) |
| Content Consumed | Engagement depth |
| Sessions per Week | Habit formation |

**E-commerce:**
| Option | When to Use |
|--------|-------------|
| Repeat Purchase Rate | Retention focus |
| Orders per Customer | Frequency matters |
| Revenue per Customer | Value optimization |

### Input Metrics Tree

Every North Star needs a tree of supporting input metrics:

```
North Star: Weekly Active Teams
│
├── Acquisition
│   ├── New team signups
│   └── Signups by channel
│
├── Activation
│   ├── Teams completing onboarding
│   └── Time to first value action
│
├── Engagement
│   ├── Features used per team
│   ├── Messages sent per team
│   └── Integrations connected
│
├── Retention
│   ├── D7/D30 team retention
│   └── Team churn rate
│
└── Expansion
    ├── Seats added per team
    └── Upgrade rate
```

---

## Metrics by Business Model

### B2B SaaS Metrics

**Primary:**
- MRR/ARR
- Net Revenue Retention
- Logo Churn Rate
- CAC Payback Period

**Health Benchmarks:**

| Metric | Good | Great |
|--------|------|-------|
| NRR | >100% | >120% |
| Logo churn | <5% annual | <3% annual |
| CAC payback | <18 months | <12 months |
| Gross margin | >70% | >80% |

### Marketplace Metrics

**Primary:**
- GMV (Gross Merchandise Value)
- Take Rate
- Liquidity (matches/listings)
- Repeat Rate

**Health Benchmarks:**

| Metric | Good | Great |
|--------|------|-------|
| Take rate | 10-15% | 15-25% |
| Supply liquidity | >80% | >90% |
| Buyer repeat rate | >30% | >50% |

### Consumer Subscription Metrics

**Primary:**
- Monthly/Annual subscribers
- Subscriber churn
- LTV:CAC
- Engagement (sessions, time)

**Health Benchmarks:**

| Metric | Good | Great |
|--------|------|-------|
| Monthly churn | <8% | <5% |
| Free-to-paid | >2% | >5% |
| DAU/MAU | >20% | >40% |

### E-commerce/D2C Metrics

**Primary:**
- Revenue
- Gross Margin
- CAC
- Repeat Purchase Rate

**Health Benchmarks:**

| Metric | Good | Great |
|--------|------|-------|
| Repeat rate | >25% | >40% |
| Gross margin | >50% | >65% |
| CAC payback | First order | <3 months |

---

## Metrics Anti-Patterns

### Vanity Metrics

Metrics that look good but don't drive decisions:

| Vanity Metric | Better Alternative |
|---------------|-------------------|
| Total signups | Active users |
| Page views | Engaged sessions |
| App downloads | D7 retention |
| Total revenue | Revenue growth rate |
| Followers | Engagement rate |

### Gaming Potential

Watch for metrics that can be artificially inflated:

| Metric | Gaming Risk | Mitigation |
|--------|-------------|------------|
| Signups | Fake accounts | Require verification |
| Active users | Bot activity | Define "active" precisely |
| NPS | Survey timing | Random sampling |
| Sessions | Auto-refresh | Minimum duration |

### Metric Overload

**Signs of too many metrics:**
- Dashboard has >15 metrics
- Team can't name top 3 metrics
- Different teams optimize different metrics
- Metrics conflict with each other

**Solution:** Establish clear hierarchy:
1. North Star (1 metric)
2. Health metrics (3-5 metrics)
3. Diagnostic metrics (unlimited, for debugging)

### Leading vs Lagging Imbalance

**All lagging indicators = Flying blind**
- Revenue (lagging) without pipeline (leading)
- Churn (lagging) without engagement signals (leading)

**All leading indicators = No accountability**
- Activities tracked without outcomes measured

**Balanced scorecard:**
- 1-2 lagging (confirm results)
- 2-3 leading (predict future)
- Track both, act on leading

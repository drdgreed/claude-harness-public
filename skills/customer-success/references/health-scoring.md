# Customer Health Scoring Reference

## Health Score Components

### Core Dimensions

| Dimension | Weight | What It Measures |
|-----------|--------|------------------|
| **Product Usage** | 35-45% | Are they using the product? |
| **Engagement** | 20-30% | Are they engaged with us? |
| **Relationship** | 15-25% | Do we have strong contacts? |
| **Financial** | 10-15% | Are they paying and growing? |
| **Sentiment** | 5-15% | How do they feel about us? |

### Product Usage Signals

| Signal | Red | Yellow | Green |
|--------|-----|--------|-------|
| **Login frequency** | No login 14+ days | 1-2x/week | 3+ times/week |
| **Feature breadth** | 1 feature only | 2-3 features | 4+ features |
| **Core action volume** | Declining >30% | Flat or slight decline | Growing |
| **User adoption** | <25% of seats active | 25-75% active | >75% active |
| **Integration health** | Disconnected | Partial | Fully connected |

### Engagement Signals

| Signal | Red | Yellow | Green |
|--------|-----|--------|-------|
| **Support tickets** | Multiple escalations | Normal volume | Low volume, positive |
| **Response to outreach** | No response | Delayed response | Prompt response |
| **Event attendance** | Never attends | Occasional | Regular attendee |
| **Training completion** | No training | Partial | Completed |
| **Community participation** | None | Lurker | Active contributor |

### Relationship Signals

| Signal | Red | Yellow | Green |
|--------|-----|--------|-------|
| **Champion strength** | No champion | Weak/new champion | Strong advocate |
| **Multi-threading** | Single contact | 2-3 contacts | 4+ contacts |
| **Executive sponsor** | None identified | Identified, not engaged | Engaged exec |
| **Champion risk** | Left/leaving | At risk | Stable |
| **Relationship depth** | Transactional | Professional | Partnership |

### Financial Signals

| Signal | Red | Yellow | Green |
|--------|-----|--------|-------|
| **Payment status** | Failed/overdue | Late payments | On-time |
| **Contract value trend** | Downgraded | Flat | Expanded |
| **Renewal status** | At risk | Unknown | Confirmed |
| **Expansion potential** | None | Possible | Identified opportunity |

### Sentiment Signals

| Signal | Red | Yellow | Green |
|--------|-----|--------|-------|
| **NPS score** | Detractor (0-6) | Passive (7-8) | Promoter (9-10) |
| **CSAT (support)** | <3 average | 3-4 average | >4 average |
| **Verbal feedback** | Negative | Neutral | Positive |
| **Social mentions** | Complaints | None | Praise |

---

## Health Score Models

### Model 1: Simple Points System (Early Stage)

**Best for:** <100 customers, spreadsheet-based

| Criterion | Red (0 pts) | Yellow (1 pt) | Green (2 pts) |
|-----------|-------------|---------------|---------------|
| Last login | >14 days | 7-14 days | <7 days |
| Feature adoption | 1 feature | 2-3 features | 4+ features |
| Support sentiment | Negative | Neutral | Positive |
| Champion access | No response | Limited | Strong |
| NPS/feedback | Detractor | Passive | Promoter |

**Total: 0-10 points**
- 8-10: Healthy (Green)
- 5-7: Needs attention (Yellow)
- 0-4: At risk (Red)

### Model 2: Weighted Score (Growth Stage)

**Best for:** 100-500 customers, CRM-based

```
Health Score = 
  (Usage Score × 0.40) +
  (Engagement Score × 0.25) +
  (Relationship Score × 0.20) +
  (Financial Score × 0.15)
```

Each component scored 0-100:

**Usage Score (0-100):**
- Login frequency: 30 pts
- Feature adoption: 30 pts
- Core actions: 40 pts

**Engagement Score (0-100):**
- Response rate: 40 pts
- Support interactions: 30 pts
- Training/events: 30 pts

**Relationship Score (0-100):**
- Champion strength: 40 pts
- Multi-threading: 30 pts
- Executive sponsor: 30 pts

**Financial Score (0-100):**
- Payment health: 40 pts
- Contract trend: 30 pts
- Expansion signals: 30 pts

### Model 3: Predictive Score (Scale Stage)

**Best for:** 500+ customers, data warehouse + ML

Features for churn prediction model:
- Days since last login
- Login trend (30-day slope)
- Feature usage breadth
- Core actions per week
- Support ticket volume
- Support ticket sentiment
- Response to CSM outreach
- NPS history
- Contract value
- Days to renewal
- Champion changes

**Output:** Probability of churn in next 90 days

**Risk Tiers:**
- Low: <20% churn probability
- Medium: 20-50%
- High: 50-80%
- Critical: >80%

---

## Health Score Thresholds

### Setting Thresholds

**Method 1: Percentile-Based**
- Top 20%: Green
- Middle 60%: Yellow
- Bottom 20%: Red

**Method 2: Outcome-Based**
Analyze historical data:
- What score did churned customers have 90 days before?
- What score do renewing customers typically have?
- What score do expanding customers typically have?

**Method 3: Expert Judgment**
Start with intuition, refine with data:
- Red: "I would be surprised if they renewed"
- Yellow: "Could go either way"
- Green: "Very likely to renew and expand"

### Threshold Calibration

**Quarterly Review:**
1. What % of customers are in each tier?
2. Did red customers actually churn more than green?
3. Are thresholds too sensitive (too many false alarms)?
4. Are thresholds too relaxed (missed real risks)?

**Target Distribution:**
- Green: 50-60% of customers
- Yellow: 30-40%
- Red: 10-20%

If >30% are red, thresholds may be too sensitive.

---

## Health Score Actions

### Action Matrix

| Health | CSM Action | Frequency | Goal |
|--------|------------|-----------|------|
| **Green** | Expansion focus, QBR | Quarterly | Grow ARR, build advocacy |
| **Yellow** | Engagement boost | Bi-weekly | Return to green |
| **Red** | Intervention | Immediate | Save or learn |

### Green Account Playbook

**Monthly:**
- Monitor for changes (automated alerts)
- Share relevant content/updates

**Quarterly:**
- QBR focused on value + expansion
- Referral/case study asks
- Introduce new features

**At Renewal:**
- Discuss growth, multi-year
- Introduce new stakeholders to deepen relationship

### Yellow Account Playbook

**Immediate:**
- Review what's driving yellow status
- Reach out with specific value proposition

**Weekly:**
- Monitor health score changes
- Track response to outreach

**Bi-weekly:**
- Check-in call/email
- Provide resources for stuck areas
- Document blockers

**Goal:** Return to green within 30-60 days

### Red Account Playbook

**Within 24 hours:**
- Escalate to CS leadership
- Attempt direct contact (phone > email)
- Review all recent signals

**Within 48 hours:**
- If contact made: Build save plan
- If no contact: Multi-channel outreach

**Save Plan Components:**
1. Identify root cause
2. Propose concrete resolution
3. Set success milestones
4. Define timeline
5. Assign clear owners

**If Save Fails:**
- Conduct exit interview
- Document learnings
- Plan for potential win-back

---

## Health Score Implementation

### Stage 1: Manual (0-100 Customers)

**Setup:**
1. Create spreadsheet with customer list
2. Add health dimensions as columns
3. Score each customer weekly
4. Review in team meeting

**Template Columns:**
- Customer Name
- ARR
- Last Login Date
- Feature Adoption (1-3)
- Support Sentiment (+/0/-)
- Champion Status (Strong/Weak/None)
- NPS Score
- Overall Health (Red/Yellow/Green)
- Notes
- Action Items

### Stage 2: CRM-Based (100-500 Customers)

**Setup:**
1. Add health score fields to CRM (HubSpot, Salesforce)
2. Create scoring rules or formulas
3. Build dashboard showing health distribution
4. Set up alerts for score changes

**Automation:**
- Daily score calculation
- Alerts when score drops
- Weekly health report to team
- Red account escalation workflow

### Stage 3: Dedicated Platform (500+ Customers)

**Tools:**
- Gainsight
- ChurnZero
- Totango
- Vitally
- Planhat

**Features:**
- Automated data collection
- ML-based scoring
- Playbook automation
- Health trend analysis
- Customer journey mapping

---

## Health Score Reporting

### Weekly Health Report

**Summary:**
- Total customers by health tier
- Week-over-week changes
- Customers that improved/declined
- Red accounts requiring action

**Format:**
```
Health Summary (Week of [Date])

Green: 150 (60%)  [↑5 from last week]
Yellow: 75 (30%) [↓3 from last week]
Red: 25 (10%)    [↓2 from last week]

New Reds This Week: 3
- Customer A: Usage dropped 60%
- Customer B: No login 21 days
- Customer C: NPS detractor

Reds Saved This Week: 5
- Customer D: Completed training, usage recovered
```

### Monthly Health Trends

Track over time:
- Health distribution trend
- Correlation: health → churn
- Correlation: health → expansion
- Time in yellow before red
- Save rate for red accounts

### Health → Renewal Correlation

Analyze:
- What % of green accounts renewed?
- What % of yellow renewed?
- What % of red renewed?

Use this to set renewal forecasts and validate scoring model.

---

## Common Pitfalls

### Scoring Mistakes

| Mistake | Problem | Fix |
|---------|---------|-----|
| Too many factors | Complexity, hard to act | Start with 5-7 factors |
| Equal weighting | Ignores what matters | Weight by churn correlation |
| Static thresholds | Miss changes in business | Quarterly calibration |
| No human override | Miss context | Allow CSM adjustment with notes |
| Vanity inputs | Looks good, doesn't predict | Validate against outcomes |

### Process Mistakes

| Mistake | Problem | Fix |
|---------|---------|-----|
| Score without action | Wasted effort | Tie every tier to playbook |
| Alert fatigue | Ignored alerts | Tune sensitivity |
| No ownership | Nobody acts | Assign every account |
| No review cadence | Stale scores | Weekly team review |
| Blame game | Defensive culture | Focus on learning |

---

## SQL for Health Scoring

### Basic Usage Score

```sql
WITH usage_metrics AS (
  SELECT
    customer_id,
    COUNT(DISTINCT DATE(event_time)) as active_days_30d,
    COUNT(DISTINCT feature_name) as features_used,
    COUNT(*) as total_events
  FROM product_events
  WHERE event_time >= CURRENT_DATE - INTERVAL 30 DAY
  GROUP BY customer_id
)

SELECT
  c.customer_id,
  c.name,
  COALESCE(u.active_days_30d, 0) as active_days,
  COALESCE(u.features_used, 0) as features,
  CASE
    WHEN u.active_days_30d >= 15 AND u.features_used >= 4 THEN 'Green'
    WHEN u.active_days_30d >= 5 OR u.features_used >= 2 THEN 'Yellow'
    ELSE 'Red'
  END as usage_health
FROM customers c
LEFT JOIN usage_metrics u ON c.customer_id = u.customer_id
WHERE c.status = 'active';
```

### Health Score Change Detection

```sql
WITH current_scores AS (
  SELECT customer_id, health_score, health_tier
  FROM customer_health
  WHERE score_date = CURRENT_DATE
),
previous_scores AS (
  SELECT customer_id, health_score, health_tier
  FROM customer_health
  WHERE score_date = CURRENT_DATE - INTERVAL 7 DAY
)

SELECT
  c.customer_id,
  c.name,
  p.health_tier as previous_tier,
  curr.health_tier as current_tier,
  curr.health_score - p.health_score as score_change
FROM customers c
JOIN current_scores curr ON c.customer_id = curr.customer_id
JOIN previous_scores p ON c.customer_id = p.customer_id
WHERE curr.health_tier != p.health_tier
ORDER BY score_change ASC;
```

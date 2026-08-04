# NPS & CSAT Reference

## NPS Deep Dive

### NPS Calculation

```
NPS = % Promoters (9-10) - % Detractors (0-6)
```

**Example:**
- 100 responses
- 50 Promoters (9-10): 50%
- 30 Passives (7-8): 30%
- 20 Detractors (0-6): 20%
- NPS = 50% - 20% = +30

### NPS Benchmarks by Industry

| Industry | Median NPS | Top Quartile |
|----------|------------|--------------|
| B2B SaaS | 35 | 55+ |
| E-commerce | 45 | 65+ |
| Financial Services | 35 | 50+ |
| Healthcare | 40 | 55+ |
| Telecommunications | 20 | 35+ |
| Airlines | 25 | 45+ |

### NPS Benchmarks by Segment (B2B SaaS)

| Segment | Median | Good | Excellent |
|---------|--------|------|-----------|
| SMB | 30 | 40+ | 55+ |
| Mid-Market | 35 | 45+ | 60+ |
| Enterprise | 40 | 50+ | 65+ |

---

## NPS Survey Design

### Core Question

> "On a scale of 0-10, how likely are you to recommend [Product] to a friend or colleague?"

**Display Options:**
- Numeric buttons (0-10)
- Star rating (1-5) - not recommended, loses nuance
- Slider

### Follow-up Questions by Segment

**For Promoters (9-10):**
1. "What do you love most about [Product]?" (Required, open text)
2. "Would you be willing to leave a public review?" (Optional, Yes/No)
3. "Can we feature you as a customer reference?" (Optional, Yes/No)

**For Passives (7-8):**
1. "What would it take for you to rate us a 9 or 10?" (Required, open text)
2. "What's one thing we could improve?" (Optional, open text)

**For Detractors (0-6):**
1. "We're sorry to hear that. What's the main reason for your score?" (Required, open text)
2. "What could we do to improve your experience?" (Required, open text)
3. "Would you be open to a call to discuss your feedback?" (Optional, Yes/No)

### Additional Context Questions (Optional)

- "Which features do you use most?" (Multiple select)
- "How would you rate our support?" (1-5 scale)
- "How easy is [Product] to use?" (1-5 scale)

---

## NPS Survey Timing

### Relationship NPS (rNPS)

Periodic surveys measuring overall sentiment:

| Frequency | Best For | Considerations |
|-----------|----------|----------------|
| Monthly | High-volume, fast-changing | Survey fatigue risk |
| Quarterly | Standard B2B SaaS | Recommended starting point |
| Semi-annually | Enterprise, low volume | May miss trends |

**Best Practices:**
- Same day each month/quarter (e.g., first Tuesday)
- Rotate recipients to avoid fatigue (survey each customer 2-4x/year)
- Exclude customers <30 days old

### Transactional NPS (tNPS)

Event-triggered surveys:

| Trigger | Timing | Purpose |
|---------|--------|---------|
| Post-onboarding | Day 30 | Measure first impression |
| Post-support ticket | 24h after close | Measure support quality |
| Post-feature launch | 7 days after use | Measure feature satisfaction |
| Pre-renewal | 60 days out | Early warning system |
| Post-upgrade | 14 days after | Measure expansion experience |

---

## NPS Survey Templates

### Email Survey

**Subject:** Quick question: How are we doing?

```
Hi [Name],

We'd love your feedback on [Product].

How likely are you to recommend [Product] to a colleague?

[0] [1] [2] [3] [4] [5] [6] [7] [8] [9] [10]
Not at all likely          Extremely likely

Click a number to respond - it takes 10 seconds.

Thank you!
[Team Name]
```

### In-App Survey

```
┌─────────────────────────────────────────────────┐
│  How likely are you to recommend [Product]      │
│  to a friend or colleague?                      │
│                                                 │
│  [0][1][2][3][4][5][6][7][8][9][10]             │
│  Not likely              Very likely            │
│                                                 │
│  [Maybe Later]  [Never Ask Again]               │
└─────────────────────────────────────────────────┘
```

---

## NPS Response Handling

### Response SLA by Segment

| Segment | SLA | Owner | Action |
|---------|-----|-------|--------|
| Detractors (0-6) | 24 hours | CSM/CS Lead | Personal call |
| Passives (7-8) | 48 hours | CSM | Email follow-up |
| Promoters (9-10) | 1 week | CSM/Marketing | Thank you + referral ask |

### Detractor Response Playbook

**Step 1: Acknowledge (Within 24 hours)**
```
Hi [Name],

Thank you for sharing your feedback. I'm sorry to hear about your experience.

I'd love to understand more so we can make things right. Would you be available for a 15-minute call this week?

[Calendar Link]

[CSM Name]
```

**Step 2: Call Structure**
1. Thank them for candor
2. Ask clarifying questions
3. Understand root cause
4. Propose resolution
5. Set follow-up timeline

**Step 3: Resolution**
- Address issue if possible
- If product gap, explain roadmap timeline
- Offer goodwill gesture if appropriate
- Document feedback

**Step 4: Follow-up (2 weeks later)**
- Confirm issue resolved
- Check if sentiment improved
- Ask if they'd re-score

### Promoter Response Playbook

**Step 1: Thank You Email**
```
Hi [Name],

Thank you for the amazing feedback! It means a lot to our team.

Since you've had such a great experience, I have a small ask: would you be open to any of these?

• Leave a review on [G2/Capterra]: [Link]
• Be a reference for prospective customers
• Join a quick case study conversation

No pressure at all – and thanks again for your support!

[Name]
```

**Step 2: Track and Manage References**
- Add to reference list in CRM
- Note what they agreed to
- Don't over-ask (max 1-2 requests per year)

---

## CSAT Implementation

### CSAT Question

> "How satisfied were you with [specific interaction]?"

**Scale Options:**

| Scale | Labels | When to Use |
|-------|--------|-------------|
| 1-5 | Very Dissatisfied → Very Satisfied | Standard |
| 1-7 | Strongly Disagree → Strongly Agree | Academic/research |
| 😡😕😐🙂😊 | Emoji scale | Consumer, quick surveys |

### CSAT Calculation

```
CSAT = (Satisfied Responses / Total Responses) × 100

"Satisfied" = Top 2 box scores (4-5 on 5-point scale)
```

### CSAT Triggers

| Interaction | When to Send | Channel |
|-------------|--------------|---------|
| Support ticket closed | 1-24 hours after | Email or in-app |
| Onboarding complete | Day 7-14 | Email |
| Feature first use | After 3rd use | In-app |
| Live chat ended | Immediately | Chat widget |
| Phone call ended | Immediately | IVR or SMS |

### CSAT Survey Template

**Post-Support Email:**

Subject: How did we do?

```
Hi [Name],

Your support ticket "[Ticket Title]" was recently resolved.

How satisfied were you with this support experience?

⭐⭐⭐⭐⭐
[1] [2] [3] [4] [5]
Not at all    Very

[Optional: What could we improve?]
[Text box]

Thank you!
[Support Team]
```

---

## Customer Effort Score (CES)

### CES Question

> "How easy was it to [complete task/resolve issue]?"

**Scale:** 1-7 (Very Difficult → Very Easy)

### CES Calculation

```
CES = Average score across all responses
```

### When to Use CES vs CSAT vs NPS

| Metric | Measures | Best For |
|--------|----------|----------|
| **NPS** | Loyalty, advocacy | Overall relationship |
| **CSAT** | Satisfaction | Specific interactions |
| **CES** | Effort/friction | Process evaluation |

---

## Reporting and Analysis

### NPS Dashboard Components

**Summary Metrics:**
- Current NPS score
- Trend (vs. last period)
- Response count and rate
- Breakdown by segment

**Segment Analysis:**
- NPS by customer segment (SMB/Mid/Enterprise)
- NPS by tenure
- NPS by plan type
- NPS by use case

**Trending:**
- Rolling 90-day NPS trend
- Month-over-month comparison
- Year-over-year comparison

### NPS Analysis Questions

| Question | What It Reveals |
|----------|-----------------|
| Which segments have highest NPS? | Where product fits best |
| Which have lowest? | Fit problems or expectation gaps |
| How does NPS change with tenure? | Onboarding vs. ongoing satisfaction |
| What themes appear in comments? | Root causes |
| Does NPS predict churn? | Correlation analysis |

### Comment Analysis

**Categorize Open-Ended Responses:**

| Category | Examples | Action Owner |
|----------|----------|--------------|
| Feature Requests | "Wish you had X" | Product |
| Bugs/Issues | "X doesn't work" | Engineering |
| UX/Usability | "Hard to find X" | Design |
| Support | "Slow response" | Support |
| Pricing | "Too expensive" | Sales/Finance |
| Positive | "Love X feature" | Marketing |

---

## Survey Tools

### NPS/CSAT Platforms

| Tool | Best For | Price Range |
|------|----------|-------------|
| Delighted | Simple NPS | $224-449/mo |
| Wootric (InMoment) | In-app surveys | Custom |
| AskNicely | NPS + follow-up | Custom |
| SatisMeter | In-app + email | $49-199/mo |
| Typeform | Beautiful surveys | $25-83/mo |
| SurveyMonkey | General surveys | $25-75/mo |

### Integrated Solutions

| Tool | Includes | Best For |
|------|----------|----------|
| Intercom | In-app + email surveys | Existing Intercom users |
| Zendesk | Post-ticket CSAT | Support teams |
| HubSpot | Email surveys | CRM users |
| Gainsight | NPS + health scoring | Enterprise CS |

---

## Best Practices

### Do's

- ✅ Keep surveys short (2-3 questions max)
- ✅ Follow up on every detractor
- ✅ Share NPS scores company-wide
- ✅ Track trends, not just snapshots
- ✅ Segment your analysis
- ✅ Close the loop with respondents
- ✅ Act on feedback visibly

### Don'ts

- ❌ Survey too frequently (fatigue)
- ❌ Only survey happy customers (gaming)
- ❌ Ignore detractor comments
- ❌ Treat NPS as the only metric
- ❌ Compare to industry without context
- ❌ Punish employees for low scores
- ❌ Ask leading questions

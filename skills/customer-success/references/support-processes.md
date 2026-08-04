# Support Processes & QBR Reference

## Support Tier Structure

### Three-Tier Model

| Tier | Handles | Skills Required | Response SLA |
|------|---------|-----------------|--------------|
| **Tier 1** | FAQs, how-to, basic issues, account questions | Product knowledge, communication | <4 hours |
| **Tier 2** | Technical issues, bugs, complex configurations | Technical depth, troubleshooting | <8 hours |
| **Tier 3** | Engineering escalations, custom development | Engineering skills | <24 hours |

### Escalation Criteria

**Tier 1 → Tier 2:**
- Can't resolve in 2 interactions
- Requires code/technical investigation
- Customer requests escalation
- Bug identified

**Tier 2 → Tier 3:**
- Requires code change
- Data integrity issue
- Security concern
- Infrastructure problem

### Escalation Process

```
1. Document issue thoroughly
2. Tag with escalation reason
3. Assign to next tier with context
4. Notify customer of escalation
5. Original owner monitors progress
```

---

## Support Metrics

### Key Performance Indicators

| Metric | Definition | Target | World-Class |
|--------|------------|--------|-------------|
| **First Response Time (FRT)** | Time to first human reply | <4 hours | <1 hour |
| **Resolution Time** | Time to fully resolve | <24 hours | <8 hours |
| **First Contact Resolution (FCR)** | % resolved in one interaction | >70% | >85% |
| **CSAT** | Post-ticket satisfaction | >90% | >95% |
| **Escalation Rate** | % escalated to Tier 2/3 | <20% | <10% |
| **Ticket Volume/Customer** | Tickets per active customer | Decreasing | — |
| **Backlog** | Unresolved tickets | <50 | <20 |

### Metric Calculations

**First Response Time:**
```
FRT = Median time from ticket creation to first human response
(Exclude auto-responses)
```

**Resolution Time:**
```
Resolution Time = Time from creation to status = "Resolved"
Calculate median, not average (outliers skew)
```

**First Contact Resolution:**
```
FCR = Tickets resolved in ≤1 interaction / Total tickets
"Interaction" = back-and-forth exchange
```

### Metrics by Channel

| Channel | FRT Target | Resolution Target |
|---------|------------|-------------------|
| Chat | <5 minutes | <30 minutes |
| Email | <4 hours | <24 hours |
| Phone | Immediate | <1 hour |
| Social | <2 hours | <12 hours |

---

## Ticket Categorization

### Category Taxonomy

| Category | Subcategories | Example |
|----------|---------------|---------|
| **How-To** | Feature usage, best practices | "How do I export data?" |
| **Bug** | Errors, unexpected behavior | "Button doesn't work" |
| **Account** | Billing, access, settings | "Can't log in" |
| **Feature Request** | New functionality | "Can you add X?" |
| **Integration** | Third-party connections | "Slack integration failing" |
| **Performance** | Speed, reliability | "Dashboard loading slowly" |

### Priority Levels

| Priority | Definition | Response SLA | Resolution SLA |
|----------|------------|--------------|----------------|
| **P1 - Critical** | Service down, data loss risk | 15 minutes | 4 hours |
| **P2 - High** | Major feature broken | 1 hour | 8 hours |
| **P3 - Medium** | Feature impaired, workaround exists | 4 hours | 24 hours |
| **P4 - Low** | Minor issue, question | 8 hours | 48 hours |

### Auto-Assignment Rules

| Signal | Assignment |
|--------|------------|
| Keywords: "urgent", "down", "broken" | P2 minimum |
| Enterprise customer | P2 minimum |
| Multiple tickets same issue | Escalate |
| VIP tag | Senior agent |
| Integration keyword | Integration specialist |

---

## Support Response Templates

### Acknowledgment Templates

**Standard Acknowledgment:**
```
Hi [Name],

Thanks for reaching out! I've received your message about [issue summary].

I'm looking into this now and will get back to you within [timeframe].

In the meantime, [any immediate suggestions if applicable].

[Agent Name]
```

**High Priority Acknowledgment:**
```
Hi [Name],

I see you're experiencing [issue]. I understand this is urgent.

I'm prioritizing this now. Here's what I'm doing:
1. [Action 1]
2. [Action 2]

I'll update you within [short timeframe].

[Agent Name]
```

### Resolution Templates

**Issue Resolved:**
```
Hi [Name],

Great news – [issue] has been resolved!

Here's what we found: [Brief explanation]

Here's how to avoid this in the future: [If applicable]

Let me know if you have any other questions.

[Agent Name]
```

**Bug Confirmed:**
```
Hi [Name],

Thanks for reporting this. I've confirmed it's a bug and escalated to our engineering team.

What we know:
- Issue: [Description]
- Impact: [Who's affected]
- Status: Under investigation

I'll update you when I have a timeline for the fix. In the meantime, here's a workaround: [If available]

[Agent Name]
```

### Closing Templates

**Positive Close:**
```
Glad I could help! Is there anything else you need?

If not, I'll close this ticket. You can always reopen it by replying.

Have a great day!
[Agent Name]
```

**CSAT Request:**
```
I'm closing this ticket now. We'd love your feedback – you'll receive a quick survey shortly.

Thanks for being a [Product] customer!
[Agent Name]
```

---

## Support Channel Setup

### Channel Comparison

| Channel | Best For | Pros | Cons |
|---------|----------|------|------|
| **Email** | Complex issues, documentation | Async, detailed | Slower |
| **Chat** | Quick questions, real-time | Fast, convenient | Requires staffing |
| **Phone** | Urgent, complex, frustrated | Personal, immediate | Expensive, doesn't scale |
| **Help Center** | Self-service, FAQs | Scalable, 24/7 | Requires maintenance |
| **Community** | Peer support, best practices | Scales, engaged users | Moderation needed |

### Channel Staffing Model

**Chat Coverage:**
```
Agents needed = (Chat volume per hour × Avg handle time) / 60
Buffer: Add 20% for breaks, spikes
```

**Email Coverage:**
```
Agents needed = Daily ticket volume / (Tickets per agent × Working hours)
Typical: 8-12 tickets/agent/hour
```

---

## QBR (Quarterly Business Review)

### QBR Purpose

1. **Demonstrate Value** — Show ROI, outcomes achieved
2. **Align on Goals** — Understand their priorities
3. **Identify Risks** — Surface concerns before renewal
4. **Find Expansion** — Uncover growth opportunities
5. **Deepen Relationship** — Build executive rapport

### QBR Deck Structure (8-10 Slides)

**Slide 1: Agenda**
```
Today's Agenda (60 min)
• Business Update (5 min)
• Value Delivered (15 min)
• Wins & Challenges (10 min)
• Product Roadmap (10 min)
• Goals & Next Steps (15 min)
• Open Discussion (5 min)
```

**Slide 2: Business Context**
```
Understanding Your World
• Recent company news/changes
• Strategic priorities this quarter
• How [Product] fits into your goals
```

**Slide 3-4: Value Delivered**
```
Your Results with [Product]
[Key Metric 1]: X → Y (Z% improvement)
[Key Metric 2]: X → Y
[Key Metric 3]: X → Y

ROI Calculation:
• Time saved: X hours/week
• Value created: $Y
• Cost of [Product]: $Z
• Net ROI: X%
```

**Slide 5: Usage Highlights**
```
How You're Using [Product]
• Active users: X (of Y seats)
• Top features used: [Feature 1, Feature 2, Feature 3]
• Usage trend: [Chart]
• Adoption recommendations: [If underutilized]
```

**Slide 6: Support Summary**
```
Support & Engagement
• Tickets this quarter: X
• Avg resolution time: Y hours
• CSAT score: Z%
• Key issues addressed: [List]
```

**Slide 7: Wins & Challenges**
```
What's Working
• [Win 1]
• [Win 2]

Areas for Improvement
• [Challenge 1] — Our plan: [Action]
• [Challenge 2] — Our plan: [Action]
```

**Slide 8: Roadmap Preview**
```
What's Coming
Q[X]:
• [Feature 1] — [Benefit to them]
• [Feature 2] — [Benefit to them]

We'd love your input on: [Feature they've requested]
```

**Slide 9: Goals & Action Plan**
```
Next Quarter Objectives
1. [Goal 1] — Success metric: [X]
2. [Goal 2] — Success metric: [Y]
3. [Goal 3] — Success metric: [Z]

Action Items:
| Item | Owner | Due |
|------|-------|-----|
| [Action] | [Name] | [Date] |
```

**Slide 10: Expansion Discussion (if appropriate)**
```
Growth Opportunities
• Additional users: [X seats available]
• New use cases: [Department/team]
• Additional features: [Upgrade benefits]

Next step: [Specific proposal]
```

### QBR Preparation Checklist

**1 Week Before:**
- [ ] Confirm attendees and calendar hold
- [ ] Send agenda preview
- [ ] Pull usage data
- [ ] Calculate ROI/value metrics
- [ ] Review support history
- [ ] Check renewal date and contract
- [ ] Identify expansion opportunities
- [ ] Review previous QBR action items

**Day Before:**
- [ ] Finalize deck
- [ ] Prepare demo if needed
- [ ] Review attendee LinkedIn profiles
- [ ] Test video/screen share
- [ ] Print backup if in-person

**Day Of:**
- [ ] Send reminder with agenda
- [ ] Have backup contact info
- [ ] Prepare note-taking template

### QBR Follow-Up

**Within 24 Hours:**
1. Send thank you email
2. Attach deck and recording
3. List agreed action items with owners
4. Confirm next meeting date

**Follow-Up Email Template:**
```
Hi [Name],

Thank you for the great conversation today! 

As discussed, here's a summary:

Key Wins This Quarter:
• [Win 1]
• [Win 2]

Action Items:
| Item | Owner | Due |
|------|-------|-----|
| [Item 1] | [Name] | [Date] |
| [Item 2] | [Name] | [Date] |

I've attached the deck and [recording link].

Our next QBR is scheduled for [Date]. Looking forward to continued partnership!

[Your Name]
```

---

## Support Tools

### Help Desk / Ticketing

| Tool | Best For | Price Range |
|------|----------|-------------|
| Zendesk | Full-featured, scalable | $49-199/agent/mo |
| Intercom | Chat + tickets combined | $74-999/mo |
| Freshdesk | Budget-friendly | Free-$95/agent/mo |
| HubSpot Service | CRM integration | Free-$1,200/mo |
| Help Scout | Simple, email-focused | $20-65/user/mo |

### Knowledge Base

| Tool | Best For | Price Range |
|------|----------|-------------|
| Zendesk Guide | Zendesk users | Included |
| Notion | Internal + external | Free-$10/user/mo |
| GitBook | Developer docs | Free-$8/user/mo |
| Helpjuice | Standalone KB | $120-500/mo |

### Chat

| Tool | Best For | Price Range |
|------|----------|-------------|
| Intercom | Full chat suite | $74-999/mo |
| Drift | Sales + support | $2,500+/mo |
| Crisp | Budget chat | Free-$95/mo |
| LiveChat | Simple chat | $20-59/agent/mo |

---

## Self-Service Strategy

### Help Center Structure

```
Help Center
├── Getting Started
│   ├── Quick Start Guide
│   ├── Account Setup
│   └── First Steps
├── Features
│   ├── [Feature 1]
│   ├── [Feature 2]
│   └── [Feature 3]
├── Integrations
│   ├── [Integration 1]
│   └── [Integration 2]
├── Billing & Account
│   ├── Plans & Pricing
│   ├── Payment Methods
│   └── Account Settings
├── Troubleshooting
│   ├── Common Issues
│   └── Error Messages
└── FAQs
```

### Article Best Practices

**Structure:**
1. Brief intro (1-2 sentences)
2. Step-by-step instructions
3. Screenshots/GIFs
4. Related articles
5. "Was this helpful?" feedback

**Writing:**
- Use active voice
- One idea per paragraph
- Numbered steps for processes
- Include search keywords
- Update when product changes

### Self-Service Metrics

| Metric | Definition | Target |
|--------|------------|--------|
| **Self-service ratio** | Searches / Tickets | >10:1 |
| **Article helpfulness** | % "Yes" on "Was this helpful?" | >70% |
| **Search success rate** | Searches with clicks | >60% |
| **Ticket deflection** | % viewing help before ticket | Increasing |

---

## Escalation to Product

### When to Escalate

| Signal | Action |
|--------|--------|
| 5+ tickets on same issue | Bug report to engineering |
| Feature request from enterprise | Product feedback log |
| Workaround-required bug | Prioritization request |
| Churn due to missing feature | Product review meeting |

### Bug Report Template

```
Bug Report: [Title]

Severity: P1/P2/P3/P4
Customers Affected: [Count]
Revenue at Risk: $[Amount]

Description:
[What's happening]

Steps to Reproduce:
1. [Step 1]
2. [Step 2]
3. [Step 3]

Expected Behavior:
[What should happen]

Actual Behavior:
[What's happening]

Workaround:
[If any]

Customer Impact:
[Specific examples]

Attachments:
[Screenshots, logs, etc.]
```

### Feature Request Template

```
Feature Request: [Title]

Requested By: [Customer names]
ARR Impact: $[Amount]
Request Count: [Number]

Problem Statement:
[What problem does this solve?]

Proposed Solution:
[Customer's suggestion]

Use Cases:
1. [Use case 1]
2. [Use case 2]

Competitive Context:
[Do competitors have this?]

Workaround:
[Current alternative]
```

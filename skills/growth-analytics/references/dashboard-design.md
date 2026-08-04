# Dashboard Design Reference

## Dashboard Templates

### Executive Dashboard (Weekly Review)

**Purpose:** Company health at a glance for leadership

**Layout (single screen, no scrolling):**

```
┌─────────────────────────────────────────────────────────────┐
│  NORTH STAR METRIC                    │  HEADLINE NUMBERS    │
│  ████████████████░░░░ 78% to goal    │  MRR: $125K (+8%)    │
│  Weekly Active Teams: 1,240           │  Customers: 312      │
│  Target: 1,600 | Last week: 1,180     │  Runway: 18 mo       │
├─────────────────────────────────────────────────────────────┤
│  FUNNEL THIS WEEK                     │  RETENTION          │
│  Visitors → Signups → Activated       │  [Retention curve]   │
│  10,000     800        320            │  D7: 42% (+3%)       │
│  Conv: 8%   Conv: 40%                 │  D30: 28% (+2%)      │
├─────────────────────────────────────────────────────────────┤
│  KEY WINS                             │  KEY RISKS           │
│  • Launched feature X                 │  • Churn up in SMB   │
│  • Closed Enterprise deal             │  • CAC rising        │
│  • Hit 1K DAU milestone               │  • Support backlog   │
└─────────────────────────────────────────────────────────────┘
```

**Metrics to Include:**
| Metric | Update Frequency | Owner |
|--------|------------------|-------|
| North Star | Daily | Product |
| MRR/ARR | Daily | Finance |
| Customer count | Daily | Sales |
| Runway | Monthly | Finance |
| Funnel conversion | Weekly | Marketing |
| Retention (D7, D30) | Weekly | Product |

### Product Dashboard (Daily)

**Purpose:** Product health and engagement metrics

```
┌─────────────────────────────────────────────────────────────┐
│  ENGAGEMENT                                                  │
│  [Line chart: DAU over last 30 days]                        │
│  DAU: 2,340 | WAU: 8,900 | MAU: 24,500                     │
│  DAU/MAU: 9.5%                                              │
├─────────────────────────────────────────────────────────────┤
│  ACTIVATION FUNNEL                    │  FEATURE ADOPTION    │
│  Signup → Onboard → Aha Moment        │  Feature A: 68%      │
│  100%      72%       45%              │  Feature B: 42%      │
│  [Funnel visualization]               │  Feature C: 23%      │
├─────────────────────────────────────────────────────────────┤
│  RETENTION COHORTS                    │  ERROR RATES         │
│  [Mini cohort heatmap]                │  API: 0.02%         │
│  Latest cohort W1: 48%                │  Web: 0.15%         │
│  Trend: ↑ vs prior month              │  Mobile: 0.08%      │
└─────────────────────────────────────────────────────────────┘
```

### Marketing/Growth Dashboard (Daily)

**Purpose:** Acquisition efficiency and channel performance

```
┌─────────────────────────────────────────────────────────────┐
│  ACQUISITION OVERVIEW                                        │
│  [Line chart: Signups by day, last 30 days]                 │
│  This week: 842 signups | Last week: 780 (+8%)              │
├─────────────────────────────────────────────────────────────┤
│  CHANNEL BREAKDOWN                    │  CAC BY CHANNEL      │
│  Organic: 45%                         │  Organic: $0         │
│  Paid: 30%                            │  Google: $45         │
│  Referral: 15%                        │  Facebook: $62       │
│  Other: 10%                           │  Content: $28        │
│  [Pie chart]                          │  [Bar chart]         │
├─────────────────────────────────────────────────────────────┤
│  CAMPAIGN PERFORMANCE                                        │
│  [Table: Campaign, Spend, Signups, CAC, Conv Rate]          │
│  Spring Sale    $5,000   150    $33    2.1%                 │
│  Retargeting    $2,000    80    $25    3.4%                 │
└─────────────────────────────────────────────────────────────┘
```

### Sales Dashboard (Daily)

**Purpose:** Pipeline health and team performance

```
┌─────────────────────────────────────────────────────────────┐
│  PIPELINE SUMMARY                     │  QUOTA ATTAINMENT    │
│  Total Pipeline: $1.2M                │  [Progress bars]     │
│  Weighted: $480K                      │  Alice: 85%          │
│  Close this month: $180K              │  Bob: 72%            │
│  [Pipeline by stage bar]              │  Carol: 110%         │
├─────────────────────────────────────────────────────────────┤
│  FUNNEL THIS MONTH                    │  VELOCITY METRICS    │
│  Leads → SQLs → Opps → Won            │  Avg deal size: $8K  │
│  500     150    45     12             │  Sales cycle: 28d    │
│  Conv: 30% → 30% → 27%                │  Win rate: 27%       │
├─────────────────────────────────────────────────────────────┤
│  DEALS TO WATCH                                              │
│  [Table: Deal, Stage, Amount, Days in Stage, Next Step]     │
│  Acme Corp    Negotiation   $45K    8d    Contract review   │
│  TechStart    Demo          $12K    3d    Follow-up call    │
└─────────────────────────────────────────────────────────────┘
```

---

## Visualization Guide

### Chart Selection Matrix

| Data Question | Best Chart | Avoid |
|---------------|------------|-------|
| How does X change over time? | Line chart | Pie chart |
| How do categories compare? | Bar chart | Line chart |
| What's the distribution? | Histogram | Line chart |
| What share does each have? | Pie (<5 items), Stacked bar | Pie (>5 items) |
| How do two variables relate? | Scatter plot | Line chart |
| What's the flow/conversion? | Funnel, Sankey | Pie chart |
| Geographic distribution? | Map | Bar chart |

### Chart Best Practices

**Line Charts:**
- Use for time series (≥5 data points)
- Start Y-axis at 0 (or clearly mark if not)
- Limit to 5-7 lines max
- Use color meaningfully

**Bar Charts:**
- Horizontal for long category names
- Vertical for time-based categories
- Sort by value (largest first) unless categorical
- Include data labels for key values

**Pie Charts:**
- Only use with ≤5 categories
- Start at 12 o'clock, go clockwise by size
- Always include percentages
- Consider donut chart alternative

**Tables:**
- Use when exact values matter
- Sort by most important column
- Highlight outliers (conditional formatting)
- Limit to 10-15 rows visible

### Color Usage

**Semantic Colors:**
- Green = Good/Positive/On track
- Red = Bad/Negative/Off track
- Yellow = Warning/Caution
- Blue = Neutral/Primary data
- Gray = Secondary/Comparison

**Color Rules:**
- Max 5-7 colors per visualization
- Colorblind-friendly palette (avoid red-green only)
- Consistent colors across dashboards (MRR always blue)
- Use saturation for emphasis

### Dashboard Layout Principles

**Visual Hierarchy:**
```
TOP LEFT = Most important (North Star)
TOP RIGHT = Supporting key metrics
MIDDLE = Detailed breakdowns
BOTTOM = Supplementary information
```

**Whitespace:**
- Don't cram everything together
- Group related metrics
- Clear separation between sections

**Information Density:**
- Executive: Low density, big numbers
- Operational: Higher density, more detail
- Analytical: Highest density, tables + charts

---

## Tool Comparison

### Free/Low-Cost Options

| Tool | Best For | Setup Effort | Limitations |
|------|----------|--------------|-------------|
| **Google Sheets** | Pre-launch, manual tracking | Low | Manual updates, limited viz |
| **Google Data Studio** | Basic dashboards | Medium | Limited transformations |
| **Metabase (OSS)** | SQL-based BI | Medium | Self-hosted required |
| **PostHog** | Product analytics | Medium | Newer, some rough edges |

### Product Analytics Tools

| Tool | Strengths | Weaknesses | Price |
|------|-----------|------------|-------|
| **Mixpanel** | Funnels, retention, easy setup | Expensive at scale | Free tier, then $25+/mo |
| **Amplitude** | Cohorts, behavioral analytics | Steeper learning curve | Free tier, then $$$$ |
| **Heap** | Auto-capture, retroactive | Can be messy | $$$$ |
| **PostHog** | Open source, self-host option | Younger product | Free self-host, cloud $$ |

### Full BI Platforms

| Tool | Best For | Complexity | Price |
|------|----------|------------|-------|
| **Looker** | Enterprise, data modeling | High | $$$$$ |
| **Tableau** | Visual exploration | Medium-High | $$$$ |
| **Metabase** | SQL users, self-hosted | Medium | Free (OSS) to $$ |
| **Mode** | Analytics teams, notebooks | Medium | $$$ |
| **Preset** | Apache Superset managed | Medium | $$ |

### Recommended Stack by Stage

**Pre-seed / Pre-launch:**
```
Analytics: Google Analytics (free)
Dashboards: Google Sheets
Investment: $0
```

**Seed / MVP:**
```
Analytics: Mixpanel or Amplitude (free tier)
Dashboards: Google Data Studio or Metabase
Investment: $0-100/mo
```

**Series A / Growth:**
```
Analytics: Mixpanel/Amplitude (paid)
Data warehouse: BigQuery or Snowflake
BI: Metabase or Mode
Investment: $500-2,000/mo
```

**Series B+:**
```
CDP: Segment
Data warehouse: Snowflake
Transformation: dbt
BI: Looker or Tableau
Analytics: Amplitude/Mixpanel
Investment: $5,000+/mo
```

---

## Metric Definitions

### Standard Definitions

**Active Users:**
```
DAU: Unique users with ≥1 [core action] in last 24 hours
WAU: Unique users with ≥1 [core action] in last 7 days
MAU: Unique users with ≥1 [core action] in last 30 days

Define "core action" specifically for your product:
- SaaS: Logged in AND performed value action
- Social: Logged in AND viewed/posted content
- E-commerce: Visited site (lower bar)
```

**Retention:**
```
D1 Retention: Users active on day 1 / Users signed up on day 0
D7 Retention: Users active on day 7 / Users signed up on day 0
D30 Retention: Users active on day 30 / Users signed up on day 0

Note: "Active on day N" means exactly day N, not cumulative
```

**Churn:**
```
Monthly Logo Churn: Customers lost this month / Customers at start of month
Monthly Revenue Churn: MRR lost this month / MRR at start of month
Net Revenue Retention: (Starting MRR + Expansion - Churn) / Starting MRR
```

**Conversion:**
```
Signup Rate: Signups / Unique visitors
Activation Rate: Users reaching aha moment / Signups
Free-to-Paid Rate: Paid conversions / Free users
```

**Unit Economics:**
```
CAC: Total S&M spend / New customers acquired
LTV: (ARPU × Gross Margin) / Churn Rate
LTV:CAC Ratio: LTV / CAC
Payback Period: CAC / (ARPU × Gross Margin)
```

### Creating a Metrics Dictionary

Every company should maintain a metrics dictionary:

| Metric | Definition | Calculation | Data Source | Owner | Update Frequency |
|--------|------------|-------------|-------------|-------|------------------|
| DAU | Daily active users | COUNT DISTINCT user_id WHERE action_date = today | events table | Product | Daily |
| MRR | Monthly recurring revenue | SUM of active subscription values | Stripe | Finance | Daily |
| CAC | Customer acquisition cost | Marketing spend / new customers | Ads + CRM | Marketing | Monthly |

---

## Dashboard Review Cadence

### Daily Standups (5-10 min)

**Look at:**
- Yesterday's key numbers vs target
- Anomalies (spikes or drops)
- Active experiments status

**Questions to ask:**
- Anything broken?
- Any wins to celebrate?
- Blockers for today?

### Weekly Business Review (30-60 min)

**Look at:**
- Week-over-week trends
- Funnel conversion changes
- Cohort retention
- Experiment results

**Questions to ask:**
- Are we on track for monthly/quarterly goals?
- What drove this week's performance?
- What experiments should we run?

### Monthly Deep Dive (60-90 min)

**Look at:**
- Monthly trends vs plan
- Cohort performance over time
- Unit economics changes
- Segment analysis

**Questions to ask:**
- Are fundamentals improving?
- What's working/not working?
- What should we prioritize next month?

### Quarterly Business Review (2-3 hours)

**Look at:**
- Quarterly performance vs plan
- Year-over-year comparisons
- Market/competitive context
- Long-term cohort behavior

**Questions to ask:**
- Did we hit our OKRs?
- What did we learn?
- What are next quarter's priorities?

---

## Dashboard Specification Template

Use this template when defining a new dashboard:

```markdown
# [Dashboard Name] Specification

## Purpose
[Who uses this dashboard and what decisions does it inform?]

## Audience
- Primary: [Role]
- Secondary: [Role]

## Update Frequency
[Real-time / Daily / Weekly / Monthly]

## Key Metrics

| Metric | Definition | Target | Data Source |
|--------|------------|--------|-------------|
| [Metric 1] | [How calculated] | [Goal] | [Table/System] |
| [Metric 2] | | | |

## Layout

[Sketch or description of dashboard layout]

Section 1: [Description]
- Chart type: [Line/Bar/Table/etc.]
- Metrics shown: [List]

Section 2: [Description]
- Chart type:
- Metrics shown:

## Filters
- Date range: [Default and options]
- Segments: [Available filters]

## Drill-downs
- [Metric 1] → [Detailed view]
- [Metric 2] → [Detailed view]

## Alerts
- [Condition] → [Notification method]

## Access
- View: [Who can see]
- Edit: [Who can modify]

## Review Cadence
- [How often is this dashboard formally reviewed]
```

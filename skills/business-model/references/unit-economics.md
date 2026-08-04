# Unit Economics

Complete guide to understanding, calculating, and optimizing unit economics for startups.

## Contents
- [Why Unit Economics Matter](#why-unit-economics-matter)
- [Core Metrics and Formulas](#core-metrics-and-formulas)
- [Benchmarks by Business Model](#benchmarks-by-business-model)
- [Diagnostic Framework](#diagnostic-framework)
- [Improvement Strategies](#improvement-strategies)
- [Spreadsheet Template](#spreadsheet-template)

---

## Why Unit Economics Matter

Unit economics measure profitability on a per-customer (or per-transaction) basis.

**For founders:**
- Validates business model viability
- Guides investment decisions
- Identifies optimization opportunities

**For investors:**
- Companies with strong unit economics are 2.5× more likely to raise follow-on funding
- Core to evaluating scalability and sustainability

**The fundamental question:** 
> Are you making more money from customers than it costs to acquire them?

---

## Core Metrics and Formulas

### Customer Acquisition Cost (CAC)

**Definition:** Total cost to acquire one new customer.

**Formula:**
```
CAC = Total Sales & Marketing Expenses / Number of New Customers Acquired
```

**What to include in S&M expenses:**
- Paid advertising spend
- Marketing team salaries
- Sales team salaries + commissions
- Marketing tools and software
- Events and sponsorships
- Content creation costs

**CAC calculation example:**
```
Q3 Marketing spend:    $30,000
Q3 Sales costs:        $50,000
Q3 Other S&M:          $10,000
-----------------------------------
Total S&M:             $90,000

New customers in Q3:   150

CAC = $90,000 / 150 = $600 per customer
```

**Segmented CAC:**
Calculate separately for different channels/segments:
- CAC from paid ads
- CAC from organic
- CAC from sales team
- CAC by customer segment (SMB vs Enterprise)

---

### Customer Lifetime Value (LTV)

**Definition:** Total revenue expected from a customer over their entire relationship.

**Simple Formula (for SaaS):**
```
LTV = ARPU × Average Customer Lifetime
```

**More Accurate Formula:**
```
LTV = (ARPU × Gross Margin) / Monthly Churn Rate
```

Or equivalently:
```
LTV = (Monthly Revenue per Customer × Gross Margin %) / Monthly Churn Rate
```

**LTV calculation example:**
```
Average Revenue Per User (ARPU):  $100/month
Gross Margin:                      80%
Monthly Churn Rate:                2%

LTV = ($100 × 0.80) / 0.02 = $4,000
```

**Advanced LTV (with expansion):**
```
LTV = (ARPU × Gross Margin × (1 + Net Revenue Retention - 1)) / Churn
```

This accounts for upsells and expansions over customer lifetime.

---

### LTV:CAC Ratio

**Definition:** Measures relationship between customer value and acquisition cost.

**Formula:**
```
LTV:CAC Ratio = Lifetime Value / Customer Acquisition Cost
```

**Interpretation:**

| Ratio | Interpretation | Action |
|-------|----------------|--------|
| < 1:1 | Losing money on every customer | 🚨 Fix immediately |
| 1:1 - 2:1 | Marginal/break-even | ⚠️ Needs optimization |
| 3:1 | Healthy, sustainable growth | ✅ Target zone |
| 3:1 - 5:1 | Strong unit economics | ✅ Optimal |
| > 5:1 | May be underinvesting in growth | 📈 Consider scaling spend |

**Example:**
```
LTV: $4,000
CAC: $600

LTV:CAC = $4,000 / $600 = 6.7:1 (Strong)
```

---

### CAC Payback Period

**Definition:** Months to recover customer acquisition cost.

**Formula:**
```
CAC Payback = CAC / (Monthly Revenue × Gross Margin)
```

Or:
```
CAC Payback = CAC / Monthly Gross Profit per Customer
```

**Example:**
```
CAC:                    $600
Monthly Revenue:        $100
Gross Margin:           80%
Monthly Gross Profit:   $80

CAC Payback = $600 / $80 = 7.5 months
```

**Benchmarks:**

| Payback Period | Assessment |
|----------------|------------|
| < 6 months | Excellent |
| 6-12 months | Good for SaaS |
| 12-18 months | Acceptable for enterprise |
| > 18 months | Cash flow concern |

---

### Gross Margin

**Definition:** Percentage of revenue retained after direct costs.

**Formula:**
```
Gross Margin = (Revenue - COGS) / Revenue × 100
```

**COGS for SaaS typically includes:**
- Hosting/infrastructure costs
- Customer support costs (direct)
- Third-party software costs (per-seat)
- Payment processing fees

**Example:**
```
Revenue:        $100,000
COGS:           $25,000

Gross Margin = ($100,000 - $25,000) / $100,000 = 75%
```

**Benchmarks by model:**

| Business Type | Target Gross Margin |
|---------------|---------------------|
| SaaS | 70-85% |
| Marketplace | 60-80% |
| E-commerce | 30-50% |
| Services | 50-70% |

---

### Churn Rate

**Customer Churn:**
```
Monthly Customer Churn = Customers Lost / Starting Customers × 100
```

**Revenue Churn:**
```
Monthly Revenue Churn = MRR Lost / Starting MRR × 100
```

**Net Revenue Retention (NRR):**
```
NRR = (Starting MRR + Expansion - Contraction - Churn) / Starting MRR × 100
```

**Benchmarks:**

| Metric | Good | Great | Best-in-class |
|--------|------|-------|---------------|
| Monthly churn | < 3% | < 2% | < 1% |
| Annual churn | < 10% | < 7% | < 5% |
| NRR | > 100% | > 110% | > 120% |

---

## Benchmarks by Business Model

### B2B SaaS

| Metric | Benchmark |
|--------|-----------|
| LTV:CAC | 3:1 to 4:1 |
| CAC Payback | < 12 months |
| Gross Margin | > 70% |
| Monthly Churn | < 2% |
| NRR | > 100% |

### B2C SaaS / Subscription

| Metric | Benchmark |
|--------|-----------|
| LTV:CAC | 3:1+ |
| CAC Payback | < 6 months |
| Gross Margin | > 70% |
| Monthly Churn | < 5% |

### Marketplace

| Metric | Benchmark |
|--------|-----------|
| Take Rate | 10-20% |
| Gross Margin | > 60% |
| GMV Growth | > 100% YoY (early) |
| Repeat Rate | > 30% |

### E-commerce / D2C

| Metric | Benchmark |
|--------|-----------|
| CAC | < First order profit |
| Gross Margin | > 30% |
| Contribution Margin | > 15% |
| Repeat Purchase Rate | > 40% |

### Enterprise

| Metric | Benchmark |
|--------|-----------|
| ACV | > $100K |
| Gross Margin | > 70% |
| Logo Churn | < 10% annually |
| LTV:CAC | 4:1 to 6:1 |

---

## Diagnostic Framework

### Red Flags and Remedies

| Problem | Diagnosis | Potential Fixes |
|---------|-----------|-----------------|
| LTV:CAC < 1 | Losing money per customer | Raise prices, cut CAC, reduce churn |
| CAC Payback > 18mo | Cash flow risk | Improve conversion, raise prices |
| Gross Margin < 50% | Cost structure issue | Reduce COGS, automate support |
| Churn > 5%/month | Value/fit problem | Improve product, target better |
| CAC increasing | Channel saturation | Find new channels, improve conversion |

### Unit Economics Health Check

Ask these questions quarterly:

1. **Acquisition efficiency:** Is CAC stable or improving?
2. **Value delivery:** Is LTV stable or growing?
3. **Cash efficiency:** Is payback period acceptable?
4. **Margin health:** Is gross margin in target range?
5. **Retention:** Is churn improving?
6. **Expansion:** Is NRR > 100%?

---

## Improvement Strategies

### Improving LTV

**Increase ARPU:**
- Add premium tiers
- Usage-based pricing
- Annual contracts (commit)
- Upsell/cross-sell

**Reduce Churn:**
- Improve onboarding
- Customer success investment
- Better product-market fit
- Contract length

**Increase Expansion:**
- Usage growth features
- Seat expansion triggers
- Add-on products

### Reducing CAC

**Improve Conversion:**
- Optimize funnel
- Better targeting
- Sales enablement
- Product-led growth

**Lower Cost Per Lead:**
- Organic channels (SEO, content)
- Referral programs
- Community building
- Partnerships

**Channel Efficiency:**
- Double down on best channels
- Cut underperforming spend
- Test continuously

---

## Spreadsheet Template

### Unit Economics Calculator Structure

**Tab 1: Inputs**
```
ACQUISITION INPUTS
------------------
Monthly Marketing Spend:          $________
Monthly Sales Costs:              $________
Other Acquisition Costs:          $________
New Customers (Monthly):          ________

REVENUE INPUTS
--------------
Average Monthly Revenue/Customer: $________
Gross Margin %:                   ________%
Monthly Churn Rate:               ________%
Monthly Expansion Rate:           ________%
```

**Tab 2: Calculations**
```
ACQUISITION METRICS
-------------------
Total Monthly S&M:                =SUM(Marketing+Sales+Other)
CAC:                              =Total S&M / New Customers

LIFETIME VALUE
--------------
Monthly Gross Profit:             =ARPU × Gross Margin %
Net Monthly Churn:                =Churn Rate - Expansion Rate
LTV:                              =Monthly Gross Profit / Net Churn

RATIOS
------
LTV:CAC Ratio:                    =LTV / CAC
CAC Payback (months):             =CAC / Monthly Gross Profit
```

**Tab 3: Sensitivity Analysis**

What-if scenarios:
- If churn improves by 1%?
- If price increases by 20%?
- If CAC decreases by 25%?

| Scenario | Churn | ARPU | CAC | LTV | LTV:CAC |
|----------|-------|------|-----|-----|---------|
| Current | 2% | $100 | $600 | $4,000 | 6.7:1 |
| Better churn | 1.5% | $100 | $600 | $5,333 | 8.9:1 |
| Higher price | 2% | $120 | $600 | $4,800 | 8.0:1 |
| Lower CAC | 2% | $100 | $450 | $4,000 | 8.9:1 |

**Tab 4: Cohort Analysis**

Track LTV realization over time:

| Cohort | Month 1 | Month 3 | Month 6 | Month 12 | Projected LTV |
|--------|---------|---------|---------|----------|---------------|
| Jan | $100 | $290 | $560 | $1,050 | $3,800 |
| Feb | $100 | $285 | $545 | $1,020 | $3,650 |
| Mar | $100 | $295 | $580 | TBD | TBD |

**Tab 5: By Segment**

Calculate unit economics per segment:

| Segment | CAC | LTV | LTV:CAC | Payback |
|---------|-----|-----|---------|---------|
| SMB | $300 | $1,500 | 5.0:1 | 4 mo |
| Mid-Market | $1,200 | $8,000 | 6.7:1 | 10 mo |
| Enterprise | $15,000 | $75,000 | 5.0:1 | 15 mo |

---

## Formula Quick Reference

```
CAC = S&M Spend / New Customers

LTV = (ARPU × Gross Margin) / Churn Rate

LTV:CAC = LTV / CAC

CAC Payback = CAC / (ARPU × Gross Margin)

Gross Margin = (Revenue - COGS) / Revenue

Monthly Churn = Lost Customers / Starting Customers

NRR = (Starting MRR + Expansion - Contraction - Churn) / Starting MRR

Customer Lifetime = 1 / Churn Rate

Contribution Margin = Revenue - Variable Costs
```

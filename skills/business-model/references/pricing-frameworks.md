# Pricing Frameworks

Comprehensive guide to pricing strategy for startups. Covers value-based, cost-plus, and competitive pricing with implementation guidance.

## Contents
- [Pricing Strategy Overview](#pricing-strategy-overview)
- [Value-Based Pricing](#value-based-pricing)
- [Cost-Plus Pricing](#cost-plus-pricing)
- [Competitive Pricing](#competitive-pricing)
- [Pricing Models for SaaS](#pricing-models-for-saas)
- [Value Metric Selection](#value-metric-selection)
- [Pricing Psychology](#pricing-psychology)
- [Pricing Process](#pricing-process)

---

## Pricing Strategy Overview

### The Three Approaches

| Strategy | Price Based On | Best For | Risk |
|----------|---------------|----------|------|
| **Value-Based** | Customer's perceived value | Differentiated products | Requires deep customer knowledge |
| **Cost-Plus** | Your costs + margin | Commodities, known costs | Ignores willingness to pay |
| **Competitive** | What competitors charge | Established markets | Race to bottom possible |

### Strategy Selection Matrix

| Your Situation | Recommended Strategy |
|----------------|---------------------|
| Unique product, clear ROI for customer | Value-based |
| Commodity product, price-sensitive market | Cost-plus or Competitive |
| New category, no direct competitors | Value-based |
| Established market, well-known alternatives | Competitive (with differentiation) |
| Early stage, testing product-market fit | Simple pricing, iterate fast |

---

## Value-Based Pricing

### Core Principle
Price based on the value customers receive, not what it costs you to deliver.

> "When your software saves a customer $100,000 annually, you can charge $30,000 instead of limiting yourself to cost plus 20%."

### The Value Stick Framework

```
┌─────────────────────────────────┐
│  Willingness to Pay (WTP)       │  ← Customer's max price
├─────────────────────────────────┤
│  CUSTOMER DELIGHT               │  ← Value captured by customer
│  (WTP - Price)                  │
├─────────────────────────────────┤
│  Price                          │  ← What customer pays
├─────────────────────────────────┤
│  FIRM MARGIN                    │  ← Value captured by company
│  (Price - Cost)                 │
├─────────────────────────────────┤
│  Cost                           │  ← Your cost to deliver
├─────────────────────────────────┤
│  SUPPLIER SURPLUS               │  ← Value captured by suppliers
│  (Cost - Supplier WTS)          │
└─────────────────────────────────┘
```

**Key insight:** Your pricing ceiling is the customer's alternative cost, not your internal costs.

### Implementing Value-Based Pricing

**Step 1: Understand Customer Value**
- What outcomes does your product create?
- What's the dollar value of those outcomes?
- What would they pay for the alternative?

**Step 2: Segment by Value**
Different customers derive different value:
- Enterprise customers may get $500K value
- SMB customers may get $10K value
- Price each segment accordingly

**Step 3: Quantify Value Delivered**
Create a value calculator:
```
Time saved per week: ___ hours
× Hourly rate: $___
× Weeks per year: 52
= Annual value: $___

Your price: 10-30% of value delivered
```

**Step 4: Test and Iterate**
- Start with hypothesis
- Test with real customers
- Adjust based on conversion and feedback

### When Value-Based Pricing Works Best
✅ Clear, quantifiable ROI  
✅ Differentiated product  
✅ Complex B2B sale  
✅ Premium positioning  

### When It's Harder
⚠️ Commodity products  
⚠️ Consumer products (harder to quantify value)  
⚠️ New category (customers don't know the value yet)  

---

## Cost-Plus Pricing

### Core Formula
```
Price = Cost × (1 + Markup %)
```

### When to Use
- Physical products with known COGS
- Services with predictable delivery cost
- Commodity markets
- Quick initial pricing (refine later)

### Limitations for Software/SaaS
- Development cost is upfront, serving additional customers is near-zero
- Ignores customer willingness to pay
- Creates a ceiling on profitability
- May underprice valuable products or overprice weak ones

### Use as Floor, Not Strategy
```
Minimum price = Cost to serve + Required margin
Optimal price = Based on value (usually higher)
```

---

## Competitive Pricing

### Core Approach
Position your price relative to competitors based on your differentiation.

### Competitive Positioning Options

| Position | Price Relative to Competitor | Strategy |
|----------|------------------------------|----------|
| **Premium** | +20-50% | Superior value justifies premium |
| **Parity** | ±10% | Compete on features, not price |
| **Value** | -20-40% | Undercut with good-enough product |
| **Disrupt** | -50%+ | Different cost structure enables lower price |

### Competitive Analysis Framework

1. **Map Competitors**
   - Direct: Same product, same market
   - Indirect: Different product, same problem
   - Alternative: Do nothing, manual process

2. **Analyze Their Pricing**
   - Price points and tiers
   - Value metric (what they charge for)
   - Packaging and features per tier

3. **Find Your Position**
   - Where are you differentiated?
   - What segments are underserved?
   - What price gaps exist?

### Competitive Pricing Risks
- Race to bottom (everyone undercuts)
- Commoditization (no differentiation)
- Copying bad strategies (competitor may be wrong)

---

## Pricing Models for SaaS

### Per-Seat / Per-User
Charge for each person using the product.

| Pros | Cons |
|------|------|
| Simple to understand | Limits adoption |
| Predictable revenue | Customers game the system |
| Easy to calculate | Not tied to value |

**Best for:** Collaboration tools, CRMs, productivity software  
**Examples:** Slack, Salesforce, Notion

### Per-Feature / Tiered
Multiple plans with escalating features.

| Pros | Cons |
|------|------|
| Natural upsell path | Feature decision complexity |
| Captures different segments | Cannibalization risk |
| Clear upgrade triggers | Requires clear tier differentiation |

**Tier Structure Best Practice:**
- **Free/Starter:** Get users in (optional)
- **Growth:** Core value for SMB
- **Pro:** Advanced features for growth companies
- **Enterprise:** Custom, high-touch, compliance

**Best for:** Products with distinct feature sets  
**Examples:** HubSpot, Mailchimp, GitHub

### Usage-Based / Consumption
Charge based on actual usage.

| Pros | Cons |
|------|------|
| Aligns with customer value | Revenue unpredictable |
| Scales naturally with customer | Billing complexity |
| Low barrier to start | Budget unpredictability for customer |

**Common Usage Metrics:**
- API calls
- Records/contacts
- Storage/bandwidth
- Messages sent
- Transactions processed

**Best for:** Infrastructure, APIs, variable-use products  
**Examples:** AWS, Twilio, Stripe

### Flat Rate
Single price for everything.

| Pros | Cons |
|------|------|
| Dead simple | Leaves money on table |
| No decision friction | Doesn't scale with value |
| Easy to communicate | May exclude some segments |

**Best for:** Simple products, early stage  
**Examples:** Basecamp, some productivity tools

### Freemium
Free tier + paid upgrades.

| Pros | Cons |
|------|------|
| Maximum top-of-funnel | Conversion challenges |
| Viral potential | Free users cost money |
| Product-led growth | May anchor on "free" |

**Conversion benchmarks:**
- Typical: 2-5% free→paid
- Good: 5-10%
- Excellent: 10%+

**Best for:** Products with viral potential, wide market  
**Examples:** Spotify, Dropbox, Slack

### Hybrid (Platform + Usage)
Base platform fee + usage-based component.

| Pros | Cons |
|------|------|
| Predictable base revenue | Complex pricing |
| Upside from usage | Harder to communicate |
| Aligns with enterprise needs | Multiple value metrics |

**Best for:** Enterprise products, infrastructure  
**Examples:** Snowflake, MongoDB Atlas

---

## Value Metric Selection

### The HOPE Framework

Evaluate potential value metrics on four criteria:

| Criterion | Question | Weight |
|-----------|----------|--------|
| **H**igh value connection | Does it correlate to customer outcomes? | High |
| **O**bvious to customer | Is it familiar and predictable? | Medium |
| **P**redictable | Can customers forecast their usage? | Medium |
| **E**asy to implement | Can you measure and bill it? | Low |

### Value Metric Evaluation Matrix

Score each metric 1-5:

| Metric | Value Connection | Obviousness | Predictability | Ease | Total |
|--------|-----------------|-------------|----------------|------|-------|
| Users | | | | | |
| Transactions | | | | | |
| API calls | | | | | |
| Revenue processed | | | | | |

**Optimal metrics:** High clarity (scores 4-5 on value connection + obviousness), High ease (easy to implement)

### Common Value Metrics by Product Type

| Product Type | Common Metrics |
|--------------|----------------|
| CRM | Contacts, users, features |
| Email marketing | Subscribers, emails sent |
| Analytics | Events tracked, users |
| Infrastructure | Compute hours, storage, API calls |
| Payments | Transactions, volume |
| Communication | Messages, seats |

---

## Pricing Psychology

### Anchoring
First number seen influences perception. Show highest tier first, or show original price before discount.

### Decoy Effect
Add a third option that makes your target option look better:
```
Basic:    $10/mo  (too limited)
Pro:      $25/mo  (target - good value)
Business: $24/mo  (decoy - makes Pro look better)
```

### Charm Pricing
$99 vs $100 → significant psychological difference
$29/mo vs $30/mo → same effect

### Annual Discount
"2 months free" > "17% off" (same discount, different framing)
Standard: 10-20% discount for annual

### Price Endings
- $.99 → Value positioning
- $.00 → Quality/premium positioning

---

## Pricing Process

### For Early Stage (Pre-PMF)
1. Start simple (flat rate or simple tiers)
2. Price higher than you think (easy to discount, hard to raise)
3. Talk to every customer about price
4. Iterate fast

### For Growth Stage
1. Segment customers by value derived
2. Design tiers for each segment
3. Test pricing changes on new customers first
4. Communicate changes to existing customers clearly
5. Consider grandfathering

### Annual Pricing Review Checklist
- [ ] How has competitive landscape changed?
- [ ] What new value are we delivering?
- [ ] What are customers actually paying vs. list?
- [ ] What's our discount rate? (Target: <15%)
- [ ] What does churn data tell us about value perception?
- [ ] Are there natural expansion opportunities we're missing?

### When to Raise Prices
- You've added significant value
- Your win rates are too high (>50%)
- Customers say you're underpriced
- You've been at same price 12+ months
- Costs have increased significantly

### How to Raise Prices
1. Communicate value added
2. Give notice (30-90 days)
3. Grandfather existing customers (optional)
4. Apply to new customers first
5. Phase in for existing customers

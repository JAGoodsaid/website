---
title: Attribution is a matching problem before it's a modeling problem
date: 2027-01-02
description: Before debating first-touch versus multi-touch, you have to reliably connect a sale to the visit that preceded it. How I used an LLM-assisted matchback to tie sold records to GA4 data, and what I'd tell any revenue team starting out.
tags: Revenue Operations, Analytics, Applied AI
---
Most attribution debates start in the wrong place. Teams argue about first-touch versus last-touch versus data-driven models while the more basic question goes unanswered: *can we reliably connect this sale to the activity that came before it?*

If you can't, the model doesn't matter. You are applying sophisticated math to a join that doesn't work.

## The problem I was solving

Clients want to know which traffic sources contribute to actual sales, not just clicks and sessions. In automotive, the sale lives in a dealer's sold records. The marketing activity lives in GA4. Reconciling the two used to take repeated manual effort, which meant it happened rarely and inconsistently.

So I built a Claude-powered matchback workflow. It compares dealer sold records with VIN-level GA4 event data and reports the first-touch traffic source associated with matched vehicle sales. It is now part of daily reporting operations.

## Why matching is the hard part

On paper, matching sounds trivial: same VIN, done. In practice, real records are messy:

- Fields are formatted differently across systems.
- Some events have partial or missing identifiers.
- A shopper may view several vehicles before buying a different one.
- Tracking gaps (see last week's post) mean some journeys are simply invisible.

This is where an LLM is genuinely useful. Rule-based matching is great for clean exact matches, but it struggles with the long tail of messy records. An LLM-assisted step can handle normalization and fuzzy cases, as long as it works inside clear rules and its matches can be reviewed.

## Three rules I follow for attribution work

### 1. Connect to real outcomes

The workflow starts from sold records, the actual business outcome, rather than treating traffic volume as success. It sounds obvious, but a lot of marketing reporting quietly substitutes activity for results.

### 2. Report match quality alongside results

An attribution report should say how much of the outcome it could explain. If only part of the sales matched, that coverage number is as important as the source breakdown. Hiding unmatched records makes the report look cleaner and makes the decisions worse.

### 3. Call it association, not causation

First-touch attribution tells you which source was associated with a sale under a defined model. It does not prove that the channel *caused* the sale or that spending more would produce more. I'm careful to frame results that way, because overclaiming attribution is how budgets get moved for the wrong reasons.

## What this means for B2B revenue teams

Swap VINs for email domains and sold records for closed-won opportunities, and this is the same problem every B2B revenue team has:

1. **Pick the outcome record.** Closed-won deals, qualified pipeline, activated accounts. Start there, not with sessions.
2. **Define the join keys.** Email, domain, account ID, UTM parameters. Know which ones you trust.
3. **Instrument the gaps.** Measure how often a key is missing, and fix tracking before tuning models.
4. **Automate the messy middle carefully.** Use rules for exact matches and AI-assisted matching for the ambiguous ones, with review on low-confidence cases.
5. **Show coverage and caveats.** Every report should say what share of outcomes it explains and what model it used.

## The payoff

Once matching is reliable and repeatable, the conversation with clients changes. Account teams can discuss how marketing connects to sales with real records behind them, and investigate which sources contribute, instead of defending click-through rates.

Fancier models can come later. Get the join right first.

Next week: what product management looks like from the operator's seat, and why internal tools deserve to be shipped like products.

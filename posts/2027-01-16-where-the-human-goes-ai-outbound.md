---
title: Where the human goes: designing review steps into AI-assisted outbound
date: 2027-01-16
description: Fully autonomous outbound sounds efficient until it sends something wrong to your best prospect. A practical way to decide where human review belongs in an AI-assisted GTM workflow.
tags: GTM Engineering, Applied AI
---
AI has made it easy to generate outbound at a scale that would have needed a whole SDR team a few years ago. Research an account, write a personalized email, push it to a sequence, all in seconds.

The question I care about isn't whether to automate outbound. It's *where the human goes*. Put review everywhere and you've built a slower SDR. Put it nowhere and you'll eventually send a confident, personalized, factually wrong email to the account you most wanted.

This post builds on a design exercise I published on my portfolio: a [signal-driven outbound system](../gtm-system-design.html). It's a proposed architecture, not a deployed system, so here I'm focusing on the reasoning behind its review steps.

## Map the workflow first

A typical AI-assisted outbound flow has five stages:

1. **Signal.** Something suggests an account might be a fit: a hiring post, product documentation, a public engineering update.
2. **Enrich.** Fill in company and contact details from an approved source.
3. **Score.** Rate fit (are they our kind of customer?) separately from intent (are they showing a reason to talk now?).
4. **Draft.** Generate a message grounded in the evidence.
5. **Send and sync.** Deliver, respect opt-outs and limits, and update the CRM.

Each stage can be automated. Not every stage should be automated the same way.

## Three questions to place the review step

For every stage, I ask:

- **How costly is a mistake?** A bad enrichment field is cheap to fix. A wrong claim in a sent email to a target account isn't.
- **Can the system tell when it's unsure?** If yes, you can route only the uncertain cases to a person. If no, review has to be broader.
- **Is the error visible later?** Errors that surface quickly in reporting can be caught downstream. Errors that disappear into a prospect's inbox can't.

Applying those, the answer usually looks like this: automate signal collection, enrichment and scoring with confidence thresholds; send ambiguous or unsupported results to manual review instead of asserting them as facts; and keep human approval on drafts, at least until you have evidence the drafts are reliable.

## Make the review fast

Human review only scales if it's quick. A few things help:

- **Show the evidence next to the draft.** The reviewer should see the source URL and timestamp behind every claim, not hunt for them.
- **Score drafts before a human sees them.** Run each draft against a rubric (accuracy, specificity, relevance, tone) and surface the ones that fail first. This is the same rubric-first approach I use for evaluating meetings.
- **Make approve, edit and reject one click.** And log which one happened.

## Let the data move the line

The review boundary shouldn't be permanent. Every approval, edit and rejection is data. If reviewers approve a certain type of draft unchanged nearly every time, that's evidence you can loosen review there. If edits keep fixing the same issue, fix the prompt or the source data.

To know whether any of it works, measure more than sends:

- accepted leads and false-positive rate on signals
- positive replies and qualified meetings
- opportunities and pipeline created
- time spent per qualified account

Compare against a baseline before changing signal weights or messaging. Otherwise you're tuning on anecdotes.

## The principle

> Automate the volume. Keep humans on the judgment calls, and use the data to learn which calls are actually judgment.

That's the same principle that runs through everything I've written here so far: define what good looks like, give the system a way to say "I'm not sure," and measure whether it's working. AI makes GTM systems faster. Good design makes them trustworthy.

Thanks for reading the first month of Field Notes. If there's a topic you'd like me to dig into, [send me a note](mailto:jagoodsaid@gmail.com).

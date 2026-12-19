---
title: The 72% problem: separating failure from uncertainty in monitoring
date: 2026-12-26
description: My first tracking monitor said most client sites were broken. They weren't. What that false alarm taught me about validation, unknown states and building monitoring people actually trust.
tags: Data Quality, Applied AI, GTM Engineering
---
The first version of my tracking monitor reported that 72% of client websites were missing their tracking tags.

If that had been true, it would have been an emergency. It wasn't true. And how I found that out shaped the way I build every monitoring system now.

## Why we needed a monitor at all

Tracking tags are the quiet foundation of marketing measurement. When a client redesigns their website or switches vendors, tags can vanish without anyone noticing. Nobody gets an error. Reporting just slowly goes wrong, and the first sign is usually an unhappy client asking why their numbers dropped.

A manually maintained checklist couldn't keep pace with a changing portfolio, so I built a daily automated check. Each morning it builds the list of eligible clients from our internal platform and live CRM records, matches each one to its expected tracking IDs, checks each website and shows status and open alerts on a shared dashboard.

## The number that was too bad to be true

When the first full run came back at 72% missing, I had two options: start sending alerts, or assume my tool was wrong.

I chose to be suspicious of my own system. I segmented the results by website provider, and the pattern jumped out. The "missing" sites clustered on platforms that load tags with JavaScript after the page renders. My checker was reading the raw HTML, so it never saw them. The tags were fine. My instrument wasn't.

If I had trusted the first number, account teams would have spent days chasing problems that didn't exist, and by the second week nobody would have believed an alert again.

## Three fixes that changed the design

### 1. Add an "unverified" state

The biggest change was conceptual. My first version had two answers: present or missing. Reality has a third: *I couldn't tell*. I added an explicit unverified state so the system could say "I don't know" instead of guessing "broken."

That single change did more for trust than any other improvement.

### 2. Use a second signal and a real browser

I added a second tracking signal so one check wasn't the only source of truth, and I moved the check into a Docker-based headless browser that actually renders JavaScript, the way a visitor's browser does. Now the monitor sees what a user sees.

### 3. Never let a failed scan erase what you know

Scans fail: sites time out, networks hiccup. I added a safeguard so a failed scan never overwrites the last known good result. A monitoring system that forgets what it knew every time it stumbles creates its own false alarms.

## Design for the person who fixes it

Detection is half the job. The other half is resolution. I built a flow where teammates can mark an issue resolved, edit tracking IDs and statuses directly, and get re-alerted if a problem comes back. The dashboard refreshes daily and is shared across the organization, so the whole team sees the same picture.

The result: account teams moved from waiting for a client complaint to proactively investigating detected issues.

## The lesson for AI systems

This was web-tracking observability, not an AI agent platform, but the lesson maps directly onto AI work:

- **Distinguish failure from uncertainty.** An LLM, a classifier or a checker that can't say "I'm not sure" will eventually say something confidently wrong.
- **Validate the instrument before trusting the reading.** When a result is surprising, segment it. Patterns in errors usually point to the measurement, not the world.
- **Make every alert actionable.** An alert without an owner and a next step is just noise with a timestamp.
- **Protect your last known good state.** Systems should fail safe, not fail forgetful.

> A monitor people ignore is worse than no monitor, because it gives everyone false confidence.

Next week: why sales attribution is a data-matching problem long before it's a modeling problem.

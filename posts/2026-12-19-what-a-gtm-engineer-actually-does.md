---
title: What a GTM engineer actually does
date: 2026-12-19
description: The title is new, but the work isn't. Here is how I define GTM engineering, the four jobs it really covers, and why operators make good ones.
tags: GTM Engineering, Revenue Operations
---
Welcome to Field Notes. Every week I'll write about the systems I build and the decisions behind them: AI workflows, CRM plumbing, evaluation, monitoring and measurement. I'm starting with the question I get most often when I describe my work: *so what does a GTM engineer actually do?*

## The short version

A GTM engineer builds and maintains the systems that move a buyer from first signal to closed revenue, and then makes those systems measurable. The "engineer" part matters: the job is not just choosing tools, it's connecting them with code, APIs and automation, and owning what happens when they break.

The title has become popular quickly, partly because AI made a lot of go-to-market work programmable. But the work existed long before the label. For most of my career I was doing it under titles like Technical Lead and Reporting & Operations Manager.

## The four jobs inside the role

When I look back at what I've built, it sorts into four jobs.

### 1. Capture and connect signals

Every GTM motion starts with a signal: a form fill, an ad lead, a website event, a hiring post, a product action. The first job is getting those signals into the right system, cleanly. At Dealer OMG that meant automating Facebook lead delivery into dealership CRMs, building HubSpot workflows to route website leads, and configuring Meta Conversions API and Google Tag Manager events so the data was trustworthy in the first place.

None of that is glamorous. All of it is load-bearing. If routing breaks, a sales team is calling leads hours late, or never.

### 2. Automate the manual step

The second job is finding the repeated human step and removing it. My current examples include an Apps Script integration that pulls advertising, streaming and email data into one place, and a Claude-powered onboarding task list that reads from HubSpot and writes status changes back so nobody keeps two records in sync by hand.

The test I use: if a smart person does the same copy-paste-check routine every week, that routine is a system waiting to be built.

### 3. Add judgment with AI, carefully

The newest job is using LLMs for tasks that used to need a human reader: scoring a sales conversation against a rubric, matching messy sold records to analytics events, drafting campaign copy within brand rules. This is where GTM engineering has changed the most in the last two years.

The key word is *carefully*. An LLM that produces a confident wrong answer inside a revenue workflow is worse than no automation, because people trust it. I'll write a whole post on evaluation next, but the short rule is: define what "good" means before you automate it.

### 4. Measure and keep it honest

The last job is proving the system works and noticing when it stops working. That covers attribution (which sources actually led to sales?), monitoring (did a site redesign just delete our tracking tags?), and plain old reporting that leadership can trust.

This is the job most often skipped, and the one that separates a demo from infrastructure.

## Why operators make good GTM engineers

I came to this from marketing and operations, not a computer science program. I've managed ad accounts, sat in on client calls, pitched products at conferences and supported launches. That turns out to be an advantage. I know what a sales rep does when a lead shows up with a bad phone number, and I know which report a client actually opens.

Good GTM engineering is less about the cleverest architecture and more about understanding the handoffs between marketing, sales, success and the data team, then making those handoffs reliable. You can learn the APIs. It's harder to learn where the friction lives without having felt it.

## What a good GTM engineer asks first

Before building anything, I try to answer five questions:

1. What is the business outcome, in one sentence?
2. Where does the signal come from, and how will we know if it's wrong?
3. Who acts on the output, and in which tool?
4. What should happen when the automation fails or isn't sure?
5. How will we measure whether this was worth building?

If I can't answer the fourth question, I'm not ready to build. Most of the systems I'm proudest of have an explicit "I don't know" path.

## What's coming in Field Notes

Over the next few weeks I'll go deeper on each of those jobs: how I evaluate LLM output with rubrics, what an early monitoring tool that flagged 72% of sites taught me about false alarms, why attribution is a matching problem before it's a modeling problem, and what product management looks like from the operator's seat.

If you're building or hiring for this kind of work, I'd love to compare notes.

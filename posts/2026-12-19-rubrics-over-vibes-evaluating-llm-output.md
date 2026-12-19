---
title: Rubrics over vibes: how I evaluate LLM output in revenue workflows
date: 2026-12-19
description: An AI summary that sounds good isn't the same as one that's useful. Here is the rubric-first approach I used to turn sales meeting transcripts into consistent scores leadership could trust.
tags: Applied AI, LLM Evaluation
---
The fastest way to lose trust in an AI workflow is to let it produce output nobody can check. It reads well, it sounds confident, and two weeks later someone notices it rated a terrible meeting as "strong rapport, clear next steps."

I ran into this while building an automation that evaluates qualifying sales meetings. Here is what I learned about making LLM output dependable enough for leadership to use.

## The workflow

The pipeline itself is simple. When a qualifying meeting happens, the automation fetches the Zoom transcript from Google Drive, runs it through a prompt and a scoring rubric, formats the assessment and emails it to executive leadership. The orchestration runs through Zapier and n8n, with OpenAI doing the evaluation and HubSpot and meeting-title rules deciding which meetings qualify.

The hard part was never the plumbing. It was deciding what the model should actually judge.

## Why "summarize this call" fails

My first instinct, like most people's, was to ask for a summary with some feedback. The results were fluent and almost useless:

- Every meeting sounded roughly the same.
- Feedback was generic ("consider asking more discovery questions").
- Two runs on the same transcript could disagree.
- Leadership had no way to compare one rep or one week to another.

An unstructured summary is a vibe. You can't trend a vibe, and you can't coach against one.

## Start from the KPI, not the prompt

What fixed it was working backwards from what leadership needed to decide. Instead of "how did the call go," the rubric asks a set of specific questions tied to the KPIs the team already cared about. Each criterion gets:

1. **A plain-language definition.** What does this criterion mean in our sales motion, not in general?
2. **A scale with anchors.** What does a low, middle and high score look like? Anchors keep the model (and humans) consistent.
3. **Required evidence.** The model has to point to what in the transcript supports the score. If it can't find evidence, that is itself a finding.
4. **A defined output format.** The same fields, in the same order, every time, so results can be compared and formatted automatically.

Once the rubric existed, the prompt nearly wrote itself. The model's job shrank from "be insightful" to "apply these criteria and show your evidence," which is a job LLMs do far more reliably.

## Design for the reader, not the model

The output goes to busy executives, so I made a few choices on their behalf:

- **Scores first, narrative second.** A reader should get the picture in ten seconds and dig in only if something stands out.
- **Specific, actionable feedback.** Each note ties back to a criterion, so coaching conversations start from the same definitions.
- **Assessment, not verdict.** The output is a standardized input for a human conversation. It is never an autonomous performance decision, and I'm explicit about that in how it's framed.

That last point matters more than any prompt trick. AI evaluation of people's work should support judgment, not replace it.

## How I check the evaluator

A rubric doesn't guarantee accuracy, so the evaluator needs evaluating too. My checklist:

- **Spot-check against my own read.** Score a handful of transcripts myself, then compare. Big disagreements usually mean a criterion is poorly defined, not that the model is broken.
- **Watch for score drift.** If everything starts clustering at the top of the scale, the anchors are too loose.
- **Test the edges.** Short meetings, meetings with mostly small talk, meetings that weren't really sales calls. The workflow should handle them gracefully, which is why meeting-title conditions filter what enters the pipeline at all.
- **Revise in one place.** Because criteria live in the rubric rather than scattered across the prompt, fixing a definition fixes it everywhere.

## Where this pattern goes next

The same structure applies well beyond meeting reviews. Any time an LLM is judging something (a support chat, an AI agent's transcript, an outbound email draft, a lead's fit) the recipe holds: capture the interaction, score it against explicit criteria with evidence, and surface exceptions for a human to investigate.

That's also how I think about AI agent quality more broadly. The teams that do well with AI won't be the ones with the cleverest prompts. They'll be the ones who wrote down what "good" means first.

Next week: what an early monitoring tool that flagged 72% of websites as broken taught me about the difference between failure and uncertainty.

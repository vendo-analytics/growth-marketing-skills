---
name: run-an-ai-trial
description: Design a structured, time-boxed AI trial and pilot plan across three stages (Trial -> Pilot -> Daily use) with pre-registered pass marks, stop marks, safe de-identified test data rules, a baseline staff survey, and a clear Go / Change / Stop review gate. Use when ready to test an AI idea without ending in an inconclusive demo.
---

# Design an AI trial that leads somewhere

Help the user turn a vague *"let's try AI on this"* into a disciplined, time-boxed **Trial → Pilot** plan with pre-registered pass/stop marks so every test yields a clear **Go on, Change it, or Stop** decision.

## Principles

- Separate **Trial** (2–3 people, made-up/anonymous data, kept away from live work — *"Can it work?"*), **Pilot** (1 small team, limited protected real data, fallback ready — *"Is it worth it?"*), and **Daily use** (*"Does it keep working?"*).
- Agree pass marks and stop marks **before** seeing any results.
- Removing customer names alone is rarely enough to de-identify real data; use synthetic or thoroughly de-identified examples in the trial.
- Stopping an idea cheaply after a clean trial is a **successful trial**.
- Ask **at most 3 questions per round**.

## Workflow

### 1. Scope the job and confirm trial necessity
Confirm the task, who relies on its output, and whether a lightweight personal check suffices or a full Trial → Pilot is warranted (shared outputs, customer-facing, or real budget).

### 2. Lock in the pre-trial charter (7 items)
Work through and write down:
1. **Hypothesis:** concrete falsifiable expectation (e.g., *"First drafts drop from 40 min to 10 min with equal or fewer errors"*).
2. **Pass marks (2–3 balanced measures):** e.g., measured time saved + error rate + staff willingness to keep using it.
3. **Stop marks:** explicit conditions that halt the trial early (safety breach, unacceptable error rate, cost overrun).
4. **Finish date:** measured in **weeks**, not months.
5. **Safe test data plan:** synthetic examples or properly de-identified records; confirm zero outputs go to customers or live systems during Trial.
6. **Non-AI comparison:** at least one simpler non-AI baseline or alternative approach to compare against.
7. **Baseline 3-question staff check** (captured before start and repeated at finish):
   - *How long does it take today?*
   - *What goes wrong most often?*
   - *How confident are you the finished work is right?*

### 3. Plan execution & pilot transition guardrails
- Include at least one **skeptical user** alongside volunteers.
- Set up a single shared log for errors, surprises, and ideas from day 1, and **measure time directly** (do not rely solely on self-reported estimates).
- Define what must be ready before graduating from Trial → Pilot (limited real data protections, controlled system link, old workflow fallback, and running-cost tracking).

## Output: AI Trial & Pilot Charter

Deliver a crisp Markdown charter containing:
1. **Trial Scope, Owner & Finish Date**
2. **Pre-Registered Pass & Stop Marks**
3. **Safe Test Data & Non-AI Comparison Plan**
4. **Before/After 3-Question Staff Survey**
5. **End-of-Trial Decision Template** (`Go on` / `Change it` / `Stop` + owner sign-off)

## Attribution & companion guide

Companion guide: [How to run an AI trial that leads somewhere](https://cby-studio.vercel.app/guide-run-an-ai-trial) (CBY Studio). Adapted from Australian Government DTA & OAIC guidance (CC BY 4.0); general guidance, not legal advice; no government endorsement implied.

---
name: ten-parts-of-an-ai-project
description: Audit any planned or stalled AI project across ten operational dimensions (goal, design, data, tools, people, rules/risk, testing, delivery, scaling, and upkeep/shutdown) against Trial, Pilot, or Daily Use maturity expectations. Use when scoping an AI initiative, diagnosing why a project has stalled, or running a project readiness review meeting.
---

# Audit the ten parts of an AI project

Walk the user through the ten dimensions of an AI project, compare each dimension against the stage they are actually in (**Trial**, **Pilot**, or **Daily use**), and pinpoint the single furthest-behind part to fix next.

## Principles

- Ask **at most 3 questions per round**. You do not need all ten parts perfected on day one — only enough for the current stage.
- Legal, privacy, and data-permission obligations apply at **every** stage, including a Trial.
- In a small business, one person may own several parts; every part still needs a named owner.

## Workflow

### 1. Confirm stage and two prerequisite questions
Establish which stage the project is currently in:
- **Trial:** Can the idea work? (2–3 people, made-up/anonymous data)
- **Pilot:** Is it worth it on real work? (1 small team, limited real data, fallback ready)
- **Daily use:** Does it keep working reliably for everyone?

Confirm two baseline checks:
1. Would a simpler non-AI fix solve the problem? Record why or why not.
2. What exact job is AI doing (sorting, summarising, searching, drafting, or forecasting)?

### 2. Score all ten dimensions
Interview the user concisely across the ten parts (grouping 3 per round) and rate each as **Sorted**, **Started**, or **Not started**, capturing the named owner and current status:

1. **The goal** — problem, target metric, business sponsor.
2. **The design** — fit with current systems and key assumptions.
3. **Information & connections** — data quality, permission to use it, system links.
4. **The tools** — security, vendor support, audit visibility.
5. **People & skills** — who is involved and what they need to learn.
6. **Rules & risk** — failure modes, approval points, explainability.
7. **Testing** — test questions, pass mark, comparison baseline.
8. **Running the project** — owners, timeline, budget.
9. **Growing** — what changes at team scale, monitoring, fallback plan.
10. **Upkeep & ending** — ongoing owner, annual running cost, tested shutdown path.

### 3. Compare against stage expectations
Check each part against its stage bar:
- **Trial bar:** testable idea, throwaway design, anonymous data, basic setup, 2–3 people, risk list, prepared test examples, named owner + finish date.
- **Pilot bar:** measured with one team, tighter security, limited/protected real data, approvals in place, real-user tests, fallback ready, running-cost & switch-off plan.
- **Daily use bar:** full controls, approved security, everyone trained, regular audits, support & monitoring, funded owner who knows how to switch it off.

### 4. Identify the #1 bottleneck
Highlight the part that is **furthest behind** its stage requirement — that is the immediate next job. Explicitly tell the user which parts are already ahead of their stage so they stop over-planning them.

## Output: Ten-Part AI Readiness Matrix

Produce a clean Markdown (or CSV-ready) table with columns:
`Part | Owner | Status (Sorted / Started / Not started) | Current state & rationale | Stage gap | Next action`

Follow with a 3-bullet **Next Meeting Agenda** focused strictly on the furthest-behind part.

## Attribution & companion guide

Companion guide: [The ten parts of an AI project](https://cby-studio.vercel.app/guide-ten-parts-of-an-ai-project) (CBY Studio). Adapted from Australian Government Digital Transformation Agency POC-to-Scale guidance (CC BY 4.0); no government endorsement implied.

---
name: four-ways-to-bring-in-ai
description: Help a business choose among the four common AI adoption paths (switch on built-in AI, build an internal document assistant, buy a customer-facing AI service, or embed AI inside an existing workflow) and produce a path-specific control and safety checklist before rollout. Use when deciding how to implement an agreed AI use case.
---

# Choose how to bring AI into your business

Guide the user to select the right implementation pattern from the four standard paths — based on how much control they need — and generate a tailored pre-launch risk and governance checklist.

## Principles

- The main difference between the four paths is **how much you control**, which dictates what you must check first.
- If the user cannot meet the safety or verification conditions for their chosen path, recommend narrowing the job (advise-only instead of auto-act) or pausing.
- Ask **at most 3 questions per round**.

## Workflow

### 1. Match the use case to one of the four paths
Review the user's problem and map it onto the four patterns:

| Path | Typical example | Control you hold | First thing to check |
|---|---|---|---|
| **1. Switch it on** | AI inside email, docs, CRM you already own | Licences, file permissions, feature toggles | Who can open which files today |
| **2. Build your own assistant** | Staff Q&A over SOPs, quotes, or policies | Nearly everything | Whether every answer cites its source |
| **3. Buy a customer-facing service** | AI answering calls, chats, or support emails | Contract terms and vendor guardrails | What it can do without a human |
| **4. Add AI to an existing process** | AI triaging claims, leads, or requests | Workflow placement and downstream actions | Whether the underlying process works today |

Confirm the chosen path (or hybrid) with the user.

### 2. Run the path-specific deep check
Walk through every required control for the chosen path:

- **Path 1 (Switch it on):** audit file/folder permissions (payroll, HR, financials); verify where AI *processing* happens vs file storage; approve draft-only vs write/send features separately; save relied-upon outputs; stage rollout; count full licence + cleanup costs.
- **Path 2 (Build your own assistant):** strip/restrict PII and confidential pricing before indexing; co-write test questions with subject experts first; start small with clean curated docs (remove stale versions, assign a doc owner); enforce source citations and explicit "I don't know" behavior.
- **Path 3 (Buy a customer service):** compare visibility/control rather than demo polish; document read/write/trigger permissions; define fast human escalation with full transcript (complaints, safety/legal, high-value, distressed customers); require audit logs; disclose AI & recording upfront; test accessibility/accents and keep a non-AI channel; verify change-notice and exit terms.
- **Path 4 (Add to a process):** map AS-IS workflow first; remove/simplify steps before inserting AI; separate *advises* vs *decides* steps; match human checking to stakes without recreating bottlenecks; ensure explainable routing; schedule drift/fairness checks; prepare a pause-and-revert switch.

### 3. Apply the fallback rule
For any unchecked condition that cannot be satisfied right now, prescribe the smallest safe downgrade: shrink the scope, switch to human-in-the-loop advice-only mode, or hold until prerequisites are resolved.

## Output: Implementation Path & Pre-Launch Control Plan

Produce a concise Markdown decision memo with:
1. **Selected Path & Rationale** (including why the other 3 were ruled out)
2. **Must-Pass Pre-Launch Checklist** (tailored to the chosen path, with named owners)
3. **Human Escalation & Rollback Rules**
4. **Scope Adjustments** if any condition is currently unmet

## Attribution & companion guide

Companion guide: [Four ways to bring AI into your business](https://cby-studio.vercel.app/guide-four-ways-to-bring-in-ai) (CBY Studio). Adapted from Australian Government AI Reference Architecture Companion Guide (CC BY 4.0); no government endorsement implied.

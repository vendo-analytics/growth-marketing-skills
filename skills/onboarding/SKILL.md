---
name: onboarding
description: Set up or resume a broader growth workspace. Collect working preferences, business context, cited public research, competitors, goals, available data and tools, and prioritized initiatives while preserving provenance and customer edits. Use for first-time growth onboarding, a company or competitor discovery interview, or resuming that setup. Ongoing business goals belong to strategy; focused setup, measurement, or implementation requests can go directly to their owning workflow.
---

# Onboard a growth workspace

Create a useful, resumable starting point rather than a long questionnaire. Coordinate existing records and workflows; do not create a parallel customer profile or present a proposal as an agreed strategy.

Read [workspace format](references/workspace-format.md) before creating or changing records.

## Tools and access

Tool names are host examples; use equivalent capabilities and report missing access explicitly.

| Capability | Typical tools | Usage |
| --- | --- | --- |
| Files — required for saved records | `Read`, `Glob`, `Grep`, `Write`, `Edit` | Discover records, save progress, and read back writes. |
| Remote records — conditional | Available connectors or `InAppBrowser` | Follow canonical remote links without creating competing local copies. |
| Public research — conditional | `WebSearch`, `FetchURL` | Retrieve company, product, pricing, customer, competitor, and official market sources. |

Onboarding requires no code execution or paid provider call. Do not request credentials for deferred tools, meaning tools the customer has chosen to set up later.

## Shared records and permissions

Follow project instructions or the customer entry document to the resource index. Resolve relative paths from the containing document. Preserve stable IDs, customer edits, unrelated sections, and existing links; keep customer records outside installed skill folders.

Save records progressively within the agreed location and permissions. Production changes, external messages, paid actions, tracker creation, and schedules require separate authorization.

## Workflow

### 1. Discover and resume

Read the index, setup and tools records, business context, glossary, strategies, research, decisions, progress, and recent evidence. Summarize what is known, what conflicts, and the first unresolved dependency. Missing access is not proof of absence; retain inaccessible authoritative links and continue only independent work.

Resume existing onboarding and progress records. Do not restart completed sections, repeat confirmed questions, or replace records because a session or assistant changed.

### 2. Confirm the working arrangement

Reuse the setup record. When `analytics-setup` is installed, use it for missing tools, platforms, work locations, permission defaults, workflows, or conventions. When it is not installed, collect only the storage, permission, and tool facts needed now, record them in the resource index (`README.md` in the records folder unless one already exists), and leave full setup open.

Confirm authoritative storage and verify read/write access before relying on it. Reuse the location the resource index already records, including one chosen by another skill, so the customer's records stay in one place. Only for a new local workspace with no index and no suitable location, propose `.agents/growth/` and confirm it. An accessible local draft is not a remotely published record.

Ask at most three unresolved questions per round. Allow deferral and incomplete answers.

### 3. Build sourced business context

Read product documents and project evidence before asking. Extend business context and glossary through `strategy` when available (any installed copy; copies under different agents are identical), or use their established native format without changing ownership. Capture only growth-relevant offering, value, customers, accounts, journeys, business model, owners, constraints, and market terms.

Public research about the customer's company, market and competitors is part of onboarding: say what you will look up before you start, and skip it only when the setup record marks web research as not allowed. Use public research to supplement, not overwrite, customer knowledge. Record publisher, canonical URL, retrieval date, supported claims, and limitations. Distinguish current facts from old or promotional claims. Show a concise sourced summary for correction and apply all five provenance states in the reference.

### 4. Understand competitors and alternatives

Start with customer-named direct products, indirect substitutes, and doing nothing when relevant. Record why each belongs, the compared segment or job, sources, and uncertainty.

Add research discoveries only with retrieved evidence and candidate status. Search rankings, shared keywords, and similar descriptions are insufficient proof of competition. Leave pricing, market share, positioning, features, and advantages unknown without evidence.

### 5. Establish goals and evidence

Use one existing or new strategy per coherent goal. Record desired outcome, segment, supported decision, baseline, target, unit, timeframe, owner, guardrails, and measurement gaps. Preserve agreed, proposed, and deferred states; leave unknown values unknown.

Inspect documents, data, and tools before requesting tracking or a provider. Distinguish an observed connection, read access, write access, and untested capability. Offer feasible routes among existing connections, customer-owned exports, authorized third-party access, public research, and actually available managed capabilities. State known access, cost, and freshness trade-offs; mark the rest for evaluation.

### 6. Propose initial initiatives

Create a short, prioritized work plan in the strategy, linked to goals and evidence. For each initiative record expected outcome, impact, confidence, effort, dependencies, required capability, owner when known, and proposed or agreed status. Explain uncertainty instead of producing false numerical precision.

Prefer initiatives that resolve a material evidence gap or advance a confirmed goal. A competitor list or completed profile is not itself a growth outcome. Do not create tracker tasks, launch campaigns, contact providers, or start monitoring without separate authorization.

## Verification and handover

Read back affected fields and links. After an ambiguous write, look for an existing record before retrying. Record unavailable readback or partial writes explicitly.

Maintain one progress section in the resource index or its linked progress record: update time, scope, completed record links, open choices, research gaps, blockers and owners, and one next action.

Return the resource index, business context, research, goals, and initiative links that actually exist. Summarize confirmed facts, researched candidates, important unknowns, and the next action. Do not claim onboarding is complete merely because files were created.

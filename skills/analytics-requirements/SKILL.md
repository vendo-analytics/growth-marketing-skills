---
name: analytics-requirements
description: Interview a customer about measurement outcomes and refine them into documented analytics requirements. Use before choosing events, planning instrumentation, or expanding an existing measurement plan.
---

# Refine measurement requirements

Turn the customer's desired decision into agreed, testable measurement requirements without assuming that new events are necessary.

Use [requirements format](references/requirements-format.md) for persistent records.

## Tools and access

Tool names are host examples; use equivalent capabilities and report missing access explicitly.

| Capability | Typical tools | Usage |
| --- | --- | --- |
| Files — required for saved requirements | `Read`, `Glob`, `Grep`, `Write`, `Edit` | Discover records, preserve stable IDs, and read back writes. |
| Repository inspection — conditional | `Read`, `Glob`, `Grep` | Answer factual questions about existing behavior and collected data. |
| Remote records — conditional | Available connectors or `InAppBrowser` | Read and update canonical remote documents within authorization. |

No SDK, browser automation, code execution, or destination access is required for the interview itself.

## Shared records and permissions

Follow project instructions or the customer entry document to the resource index. Read setup, tools, business context, glossary, existing requirements, and relevant application behavior even when invoked directly. Resolve local paths from the containing document. Filenames in references denote record roles, not mandatory local duplicates.

Reuse canonical terms and update the authoritative glossary when the customer resolves a term. Preserve stable links and customer edits; keep customer records outside installed skill folders. Follow recorded permissions. Production publishing, live account changes, customer messages, and paid actions require confirmation for each action.

When there is no resource index yet, run the interview anyway: it needs no saved records. Before the first save, get a location: use `analytics-setup` when it is installed; otherwise ask once where to save, and record that location in a resource index: `README.md` in that folder.

## Workflow

### 1. Start with intent

Find out what the customer wants to understand or improve, and what decision they would make from the answer. If they already explained both, reflect them back and proceed. If the decision is missing, make it the first of the up to three questions in this round.

Separate an outcome from an implementation hypothesis. Understanding failed activation does not automatically require tracking every click; existing server, CRM, or event data may answer the question. Distinguish client attempts, completed business actions, persistent traits, and derived metrics.

### 2. Refine three questions at a time

Ask up to three focused questions, wait for answers, then select the next three from remaining uncertainty. Offer recommendations as proposals and never treat silence as agreement.

Resolve dependencies in this order:

1. Business meaning and desired decision.
2. Actor and unit of analysis.
3. Start, success, and failure boundaries.
4. Inclusion and exclusion rules.
5. Time window and latency.
6. Useful breakdowns.
7. Identity and available data.
8. Collection and verification approach.

Explore the codebase for facts instead of asking questions it can answer. Use concrete examples to expose ambiguity, such as imported projects in activation or failed payments in purchase. Explain how each choice changes measurement.

### 3. Maintain requirements

For instrumentation without existing scope, propose one business question and one useful event as the first milestone. For broader strategy or measurement, use existing evidence where possible and choose the smallest useful result; new events are not mandatory. Agree selected destinations and positive/negative acceptance cases. Keep broader requirements visible and defer optional work only by agreement.

Write agreed facts and open questions progressively. Preserve prior decisions and stable IDs. Mark hypotheses Proposed and scoped deferrals Deferred. Link existing tracking definitions instead of copying them.

For each requirement capture name, description, decision, potential measurement, measurable success definition, data/identity needs, acceptance criteria, and unresolved choices. Reuse linked metric definitions or record formula, entity/grain, population/exclusions, time window, and sources there. Link glossary terms rather than redefining them. Include only relevant dimensions.

## Verification and handover

Present the complete requirements document for review. It is ready for implementation only when in-scope definitions and blocking choices are agreed, every outcome has a feasible measurement approach and pass/fail criteria, and deferrals are explicit. Do not mark requirements Agreed because the interview ended or a file was written.

Save to selected document/task/evidence homes, read back writes, retain real IDs/paths, and update the index when records move. Report unavailable readback and inspect for an existing record before retrying an ambiguous write. Agree fallbacks instead of claiming an unpublished draft is remote.

Update one progress section with time, scope/stage, completed work and links, open decisions, blockers with concrete next actions, and one recommended next step. On resume, reconcile records and continue unresolved questions. Implementation, live account changes, and background monitoring are outside this interview.

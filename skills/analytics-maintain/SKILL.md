---
name: analytics-maintain
description: Review and maintain analytics when application features, event contracts, or selected tools change. Use to find measurement drift, update the tracking plan, and verify affected paths during development or a requested audit.
---

# Maintain analytics measurement

Compare intended measurement with current implementation and evidence after a feature, contract, or tool change. Make proportionate authorized fixes and re-verify affected paths.

## Tools and access

Tool names are host examples; use equivalent capabilities and report missing access explicitly.

| Capability | Typical tools | Usage |
| --- | --- | --- |
| Files and repository — required | `Read`, `Glob`, `Grep`, `Write`, `Edit` | Inspect records, trace owners, and update code or documentation. |
| Diff and focused checks — conditional | `Bash` or project test runner | Scope the review and test changed paths. |
| Official documentation — conditional | `WebSearch`, `FetchURL` | Resolve uncertain SDK, provider, or platform behavior. |
| Real interaction — required for changed behavior QA | `InAppBrowser` or native device/simulator tools | Repeat affected web or native journeys. |
| Destination receipt — required for end-to-end verification | Provider API/connector or `InAppBrowser` | Inspect every affected final destination independently. |

Background services, schedulers, and continuous monitoring are outside this workflow.

## Shared records and permissions

Follow project instructions to the resource index. Read setup, tools/routes, requirements, tracking plan, decisions, business context, glossary, and the latest relevant verification. Resolve local paths from the containing document and preserve customer edits, stable IDs, and canonical links.

If no recorded baseline exists, say so and discover current behavior before proposing changes. Follow recorded permissions. Production publishing, live account changes, customer messages, and paid actions require confirmation for each action. Keep customer records and configuration outside installed skill folders.

## Workflow

### 1. Compare intent, code, and evidence

Scope the review to the requested feature, diff, tool change, or audit boundary. Trace real event owners and callers. Compare required business outcomes with current triggers, payloads, identity/consent handling, route mappings, and verified destination evidence. Read current official documentation when selected tool behavior is uncertain.

Look for missing or obsolete events, duplicate bindings, automatic-capture overlap, naming/type drift, stale code references, changed login/logout behavior, orphaned routes, and verification gaps. Distinguish intentional product changes from regressions. An empty destination or old report does not prove a newly introduced defect.

### 2. Make a proportionate change

Reuse existing modules and customer preferences. Do not rename events, alter business definitions, replace tools, or change architecture merely to make the plan tidier. Explain affected consumers before a material contract or route change and resolve the decision with the customer.

For an added or changed tool, update actual account/capability/credential references in the indexed tools record, check route ownership and duplicate delivery, and identify implementation work. Use `analytics-setup` if helpful; it is not a required dependency.

Apply authorized fixes end to end. If access is missing, leave a precise finding and next action instead of a fake wired path.

### 3. Keep artifacts useful

- Update current preferences, requirements, tool facts, and event contracts in place.
- Keep business-event definitions shared across platforms with codebase-specific bindings.
- Record material decisions and deprecations with date, decision, reason, affected IDs, and known approver; preserve superseded entries and replacements.
- Keep implementation status separate from evidence; a repaired call site does not prove receipt.
- Preserve old verification runs and update navigation links instead of copying reports.

Use the customer's selected location and established format. For local Markdown, use short indexes, detailed sections, and relative links. Split growing documents only when it improves navigation and stable links can be preserved.

### 4. Verify the changed path

Run focused checks and repeat affected real web/native journeys. Use `analytics-verify` when available; otherwise independently inspect receipt in every affected destination and save a new report with revision, environment, expected/observed values, correlation, and evidence. Use Pass, Fail, Blocked, or Not run according to actual knowledge. Include relevant negative and duplicate-emission cases.

## Verification and handover

Read back updated records and links. Report unavailable readback or partial writes and inspect for an existing record before retrying. Preserve earlier evidence and unrelated content.

Finish with findings, changes, updated files, verification results, unresolved items, and the review's scope and time. Do not imply continued watching after the session ends.

Update one progress section with time, scope/stage, completed work and links, open decisions, blockers with concrete next actions, and one next step. On resume, reconcile the summary with the current diff and records; an old verified milestone does not prove changed code.

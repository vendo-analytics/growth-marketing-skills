---
name: analytics-verify
description: Verify analytics tracking against requirements, from real web or native interactions through final destination receipt. Use for tracking QA, regression checks, payload validation, and evidence-backed verification reports.
---

# Verify tracking end to end

Exercise the real business journey and preserve evidence for each case and final destination. Treat transport and destination receipt as separate observations.

Use [verification format](references/verification-format.md) for every run.

## Tools and access

Tool names are host examples; use equivalent capabilities and report missing access explicitly.

| Capability | Typical tools | Usage |
| --- | --- | --- |
| Files — required for saved reports | `Read`, `Glob`, `Write`, `Edit` | Read requirements and prior runs; save reports and sanitized evidence. |
| Real interaction — required | `InAppBrowser` or native device/simulator/emulator tools | Exercise the actual web or native business journey. |
| Official documentation — conditional | `WebSearch`, `FetchURL` | Check receipt readback, batching/delay, region, payload, and correlation support. |
| Destination receipt — required for receipt Pass | Provider API/connector or `InAppBrowser` | Independently inspect each selected final destination. |
| Evidence capture — conditional | Host screenshot/image and structured API tools | Save sanitized UI screenshots or API responses. |

A browser simulation cannot verify a native SDK. If real interaction or receipt access is missing, record Blocked rather than manufacturing evidence.

## Shared records and permissions

Follow project instructions to the resource index. Read setup, tools/routes, requirements, tracking plan, business context, glossary, and prior verification. Resolve local paths from the containing document and preserve canonical records, customer edits, and stable links.

Use authorized test accounts and actions. Verification does not authorize a real paid order, customer messages, production publishing, live account changes, or paid actions; these require separate confirmation. Keep secrets and unrelated customer records out of evidence.

## Workflow

### 1. Establish the test boundary

Identify application/build revision, environment, URLs or app identifiers, destination accounts, SDK/container configuration, test identities, and available browser/device/API access. If expected behavior or test scope is missing, establish it with the customer before declaring results.

Inspect current official documentation for receipt readback, payload constraints, batching/delay, region, and supported correlation. Do not assume every provider has a query API. Prefer a read API that proves receipt; otherwise inspect the actual destination interface.

### 2. Build cases

Map each in-scope requirement/event to relevant positive, negative, property, identity, consent, configuration, duplicate, and receipt cases. Give each steps, expected observations, route, and bounded observation window. Use the real trigger owner and distinguish intended behavior from current implementation; resolve disagreement rather than accepting the easiest source to inspect.

For an agreed first-event milestone, verify its full selected route and case scope. A pass in one destination must not hide another required destination or negative case. Prefer the real business action over a synthetic event created solely to obtain a receipt.

### 3. Run the journey and observe each layer

Use real web interactions or native device/simulator/emulator interaction with attributable evidence. Do not substitute synthetic DOM clicks when real behavior differs.

Observe separately:

1. The business action and canonical emission occurred as expected.
2. Event, property values/types, identity, consent, and route mapping match the plan.
3. Transport accepted the request, if that evidence is available.
4. Each selected final destination independently shows receipt with the required semantics.

An SDK call, fired tag, intercepted request, HTTP success, or intermediate live feed alone is not final receipt. A receipt case may pass with independent destination evidence while an unobserved trigger-count case remains blocked.

Correlate with supported event/request IDs or an isolated test identity and time window. Do not add arbitrary payload fields the destination rejects. Bound polling using documented latency and the test deadline. If receipt remains pending at the deadline, record Blocked with the last observation; record Fail when evaluable evidence contradicts the expected outcome. Negative cases require evidence of absence in a stated window.

Check relevant route changes, repeated renders/recomposition, restarts, failed actions, denied/revoked consent, login/logout, absent optional values, duplicates, and independent destination failure.

### 4. Report and rerun

Preserve a result per case and route: Pass, Fail, Blocked, or Not run. Save new runs separately and compare only equivalent cases/revisions. Include exact missing access and distinguish agent observations from user-assisted reports.

Recommend fixes with their actual owner. Apply fixes only within authorized scope, then repeat affected cases in a new run. Refresh preview/debug sessions after relevant configuration changes. Verification is bounded session work, not ongoing monitoring.

## Verification and handover

Read back saved reports and evidence links; report unavailable readback explicitly. Never overwrite earlier results or rewrite an old Pass to cover a changed implementation.

Return the report path, actual result counts, evidence links, and unresolved prerequisites. Do not mark the whole implementation verified while required cases remain unproven.

Update one progress section with time, scope/stage, completed work and links, open decisions, blockers with concrete next actions, and one next step. Mark a first-event milestone verified only when all agreed cases pass, including every selected destination's receipt. On resume, check the recorded revision and current code before reusing evidence.

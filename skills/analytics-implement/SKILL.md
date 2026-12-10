---
name: analytics-implement
description: Implement or repair agreed analytics instrumentation in web or native codebases. Use to bind business triggers, integrate the customer's chosen SDK or routing layer, and keep event contracts aligned with application behavior.
---

# Implement analytics tracking

Implement the agreed business-event contract through the application's existing analytics owner, then verify the affected path through every selected destination.

Read [platform practices](references/platform-practices.md) for the affected codebase and [tracking-plan format](references/tracking-plan-format.md) before editing contracts.

## Tools and access

Tool names are host examples; use equivalent capabilities and report missing access explicitly.

| Capability | Typical tools | Usage |
| --- | --- | --- |
| Files and repository — required | `Read`, `Glob`, `Grep`, `Write`, `Edit` | Trace owners and consumers; edit code and canonical records. |
| Focused checks — required | `Bash` or project test runner | Run the smallest relevant tests, lint, and formatting for changed paths. |
| Official documentation — conditional | `WebSearch`, `FetchURL` | Verify the installed SDK/version and current provider contract. |
| Real interaction — required for behavior QA | `InAppBrowser` or native device/simulator tools | Exercise actual web or native journeys. |
| Destination receipt — required for end-to-end completion | Provider API/connector or `InAppBrowser` | Independently inspect each final destination. |

Local code authorization does not authorize production publishing or live account configuration.

## Shared records and permissions

Follow project instructions or the customer entry document to the resource index. Read setup, tools, requirements, tracking plan, business context, and glossary. Resolve local paths from the containing document and use canonical remote records through available access. Reuse equivalent documents; do not create local duplicates by default.

Collect only missing requirements and decisions needed for the requested change before editing. Follow recorded permissions and preserve customer edits, stable IDs, and links. Keep customer records and credentials outside installed skill folders. Production publishing, live account changes, customer messages, and paid actions require confirmation for each action.

## Workflow

### 1. Trace ownership

Find the module owning the real business action and existing analytics path. Read actual callers, initialization, identity/consent handling, automatic capture, tag/container routes, and destination mappings. A similarly named file is not proof of ownership. Inspect every relevant codebase when an event crosses client/server or mobile/web boundaries.

Reuse working application conventions. Do not introduce an oversized analytics abstraction or custom connector framework merely because SDK calls look similar.

### 2. Resolve the event contract

Record event meaning, exact firing/exclusion conditions, properties, identity, consent, route IDs, platform bindings, and test cases. Follow the customer's naming and casing. Resolve unknown business semantics with the customer rather than inferring rules from TypeScript or SDK signatures.

Bind each defined business trigger once and route from that canonical emission. Choose the authoritative owner for each business fact. A client submission attempt and confirmed server outcome are different facts unless an explicit correlation/deduplication contract says otherwise. Do not promise global exactly-once delivery.

### 3. Discover the selected tool contract

Inspect the installed SDK/version and current official documentation for collection, initialization, identity, consent, reserved names, payload limits, supported platforms, and receipt verification. Record relevant sources and verified constraints in the customer's tools record. Do not assume a capability exists because another provider has it.

- With a CDP or tag manager, emit through its existing interface and manage downstream routes there where supported. Distinguish browser and server containers.
- With direct SDKs, keep routing and transformations in the existing analytics owner, outside individual UI handlers.
- When an experimentation or advertising tool needs its own client capability, document why and keep business-event delivery unambiguous.

Public collection IDs may belong in clients; private API credentials do not. Use existing credential references and environment boundaries.

### 4. Implement the complete authorized path

Complete any agreed first-event milestone before expanding. Do not reduce an explicitly broader scope or remove a required destination because access is missing. Reuse suitable instrumentation instead of adding a demonstration-only event.

Complete initialization, trigger, payload, identity transitions, consent behavior, route mapping, and failure isolation. Preserve documented SDK retries and buffering instead of building a background service. A tracking exception must not block the customer's business action. Never silently drop fields or normalize reserved names in ways that change meaning.

### 5. Verify behavior and receipt

Run the smallest relevant checks for changed paths. Exercise actual interactions and check repeated rendering, navigation, reload/restart, failed business actions, denied consent, logout, and automatic capture where relevant. A unit test or emitted request alone does not prove destination receipt.

Use `analytics-verify` when available, or record equivalent evidence: revision, environment, steps, expected/observed values, correlation, receipt, and limitations. Inspect every selected destination independently. Missing receipt access is Blocked, not Pass. Keep authorized changes and blocked external configuration distinct.

## Verification and handover

Update real code references and implementation states in the tracking plan. Mark a contract Agreed only from customer agreement, a binding Implemented only after it exists, and receipt verified only from evidence.

Save records to selected locations, read back writes, retain real IDs/paths, and check for an existing record before retrying an ambiguous creation. Update one progress section with time, scope/stage, completed work, open decisions, blockers, and one next step. Link actual code, contracts, and evidence.

Report changed files, focused checks, per-destination results, and remaining prerequisites. Never present a partly wired path as complete. On resume, reconcile the summary with current records and code rather than redoing completed work.

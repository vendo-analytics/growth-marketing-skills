---
name: analytics-setup
description: Set up how the strategy and measurement skills work in this project. Record tools, platforms and applications, where documents, tasks, and evidence are saved, what the assistant may do without asking, which workflows are in play, and tracking conventions; save a resource index that every skill reads. Use for first-time setup, a new or changed tool, or changed working preferences. Business goals and context belong to strategy.
---

# Set up the analytics workspace

Produce a customer-owned setup record and resource index that every skill can find. Setup records how the skill set works; it does not set goals, define business terms, or replace existing instrumentation.

Use [workspace format](references/workspace-format.md) for records, defaults, permissions, and links.

## Tools and access

Tool names are host examples; use equivalent capabilities and report missing access explicitly.

| Capability | Typical tools | Usage |
| --- | --- | --- |
| Files — required for local setup | `Read`, `Glob`, `Grep`, `Write`, `Edit` | Discover instructions, save the index/setup/tools records, and verify links. |
| Repository inspection — conditional | `Read`, `Glob`, `Grep`, `Bash` | Inspect entry points, SDK initialization, routing, consent, and backend outcomes. |
| Remote records and tools — conditional | Available connectors or `InAppBrowser` | Inspect native pages, trackers, and account capabilities within authorization. |
| Official documentation — conditional | `WebSearch`, `FetchURL` | Verify current identifiers, regions, scopes, operations, and platform requirements. |

Do not request credentials for deferred tools, meaning tools the customer has chosen to set up later. Let the customer handle login and MFA; store secrets only in their secure store or ignored configuration and keep references in project records.

## Shared records and permissions

Follow project instructions or the customer entry document to the resource index. Resolve relative paths from the containing document. Keep one discoverable entry pointer, not duplicate local copies of remote documents. Never put customer configuration inside installed skill folders.

Record each action as Allowed, Ask, or Not allowed using the reference defaults. Production publishing, live account changes, customer messages, and paid actions always require confirmation for each action.

## Workflow

### 1. Discover before asking

Read existing setup preferences, tools, tracking plans, task conventions, and prior evidence. Link discovered business context, glossary, and strategies without taking ownership of their content.

Inspect actual repositories, entry points, SDK initialization, event owners, routing, consent handling, and backend outcomes relevant to the request, including native codebases. Distinguish confirmed facts, observations, proposals, and unknowns.

If records compete for ownership, surface the ambiguity. An inaccessible linked record is an access gap, not permission to replace it with guessed contents.

### 2. Gather only needed choices

Show a short sourced summary for correction. Ask at most three unresolved questions per round, prioritizing what the next useful task needs. Allow “not sure” and explicit deferral. Do not require a complete setup before useful work or force a first event for strategy or analysis.

Cover only relevant areas:

- **Platforms and applications:** repositories, environments, URLs, native bundle/package identifiers, and current implementation.
- **Tools:** actual and desired sources, analytics, advertising, CRM, experiments, routing/tag tools, warehouses, and consent systems. Record roles, not a fixed provider list.
- **Work locations:** exact document space/folder/parent, task team/project/board, code/query/evidence homes, templates, states, and conventions.
- **Permission defaults:** records, code, tracker tasks, and test-environment configuration.
- **Workflows in play:** planning only; planning and implementation; or full implementation, verification, and maintenance. Strategy routes only within this list.
- **Tracking conventions:** naming/casing, identity, consent, sensitive-field exclusions, timezone, currency, and release rules.

For local records, reuse the location the resource index already records, including one chosen by onboarding or strategy, so the customer's records stay in one place. Only when there is no index and no suitable folder, propose `analytics/` and confirm it. For external records, use selected native pages and trackers. Where the customer has no preference, use the workspace-format defaults and identify them as defaults.

For tracking, identify the routing owner: browser or server tag manager, CDP, direct SDKs, or a combination. Reuse one canonical emission path and inspect legitimate client-capability exceptions. Offer Object–Action names with independent event/property casing choices while preserving existing contracts and provider-reserved names.

### 3. Verify relevant access

For tools needed now, inspect installed versions and current official documentation for identifiers, regions, credential scopes, supported operations, and verification. Offer available connectors, APIs, or browser assistance.

Distinguish observed read access, write access, and untested capabilities. A visible page does not prove create permission; a token's presence does not prove access. Record account, environment, date, and limitations. Native bundles are client-distributed code.

If a selected document system or tracker is inaccessible, name the gap and offer an accessible draft or user-assisted transfer. Agree any alternate authoritative location and continue independent work; never claim a local draft was published remotely.

### 4. Save the setup and index

Extend existing setup and tools records in place. Save exact work locations, permission defaults, workflows, conventions, access checks, and open choices. The index links records by purpose and actual path, URL, or ID; it does not copy their contents.

Add or update a concise pointer in the customer's assistant instructions, preserving imports and surrounding content. Point multiple instruction files to the same index. In a document-only session, use the accessible entry page. Instruct skills to read the index, setup, business context, and glossary first, then save outputs at recorded locations.

Reruns preserve customer edits, stable IDs, existing choices, and unrelated tools. Record changed preferences, inspect affected routes and consumers, and identify required implementation and verification.

## Verification and handover

Read back created or updated records and verify that links resolve. If readback is unavailable, retain the returned ID/path and report the gap; check for an existing record before retrying. Update known inbound references when moving records.

Return the index, setup and tools records, observed access, unresolved choices, and one next action. Update the single progress section with completed work and blockers. Distinguish saved records from proposals.

A usable setup can contain a blocked tool; do not declare every account ready. Setup installs no synchronization, scheduler, or background monitor.

---
name: strategy
description: Start or resume strategy, analytics, and measurement work. Turn what the customer wants to get out of the work into documented outcomes, success measures, and a plan, then carry out the next useful step through diagnosis, requirements, implementation, verification, maintenance, or outcome evaluation. Use for a business goal such as improving retention, a general request such as help with analytics or what to do next, or resuming earlier work. Specific setup, requirements, implementation, verification, or maintenance requests can go directly to that work without a strategy interview.
---

# Develop and execute a growth strategy

Own the business context, glossary, goals, outcomes, success measures, approach, and work plan. When used on its own, act as the general entry point: find where work stands and continue the next useful step without requiring the customer to learn skill names. When an agent's start skill loaded this skill, that agent chooses the next skill; return each result to it.

Use [strategy record format](references/strategy-format.md) for business context, glossary, and strategy records. `analytics-setup` owns tools, platforms, work locations, permissions, workflows, and tracking conventions.

## Tools and access

Tool names are host examples; use equivalent capabilities and report missing access explicitly.

| Capability | Typical tools | Usage |
| --- | --- | --- |
| Files — required for persistent strategy | `Read`, `Glob`, `Grep`, `Write`, `Edit` | Discover and update canonical records and progress. |
| Code or data inspection — conditional | `Read`, `Grep`, `Bash`, available data connectors | Verify saved claims and inspect usable evidence before asking. |
| Remote records — conditional | Available connectors or `InAppBrowser` | Read and update customer-owned remote records. |
| Public research — conditional | `WebSearch`, `FetchURL` | Investigate context or motivation when internal evidence cannot explain it. |

Use only workflows and tools listed as in play. Do not install skills or promise unavailable capabilities.

## Shared records and permissions

Follow project instructions or the customer entry document to the resource index. Read setup, tools, business context, glossary, existing strategies, definitions, decisions, progress, and recent evidence. Resolve relative links from the containing document. Reuse canonical records and preserve customer edits and stable IDs.

Follow the recorded permission defaults. A planning or interview request does not authorize implementation. Production publishing, live account changes, customer messages, and paid actions require confirmation for each action.

## Workflow

### 1. Find where work stands

Check relevant code or configuration before trusting a saved completion claim. Summarize what is known, unresolved, and next. Surface conflicts instead of silently overwriting customer choices.

If the index or required setup is missing, use `analytics-setup` for only the missing items. Without it, agree a strategy location, create a small index, and leave other setup items open. Do not collect setup details beyond what the next step needs.

### 2. Record business context and glossary

Keep one business context record across goals: offering, value, end customers, users, accounts and relationships, main journeys, owners, and constraints. Read product documents and code before asking, then show a short sourced summary for correction. Record only what the current goal needs.

Reuse an existing glossary such as `CONTEXT.md`. Distinguish observed facts, customer statements, hypotheses, and unknowns. Resolve conflicting meanings before goals or metrics depend on them; never infer business meaning from field names.

### 3. Understand the goal

Start with what the customer wants to improve and the decision the answer supports. Reflect previous answers instead of repeating the opening. Inspect documents, code, data, and tools for facts before asking.

Ask no more than three unresolved questions per round. Resolve the next material uncertainty: entity or segment, desired behavior or outcome, current problem, constraints, success definition, timeframe, or evidence. Do not demand a complete business canvas or automatically recommend tools or events.

For retention, establish the retained entity, return behavior, cohort, window, and usable evidence. Never invent a baseline, target, cause, or intervention. Keep technical setup completion distinct from customer value.

### 4. Write the strategy as it develops

Capture goal and decision, current evidence, success measures, approach and rationale, bounded work, dependencies, and open choices. Link definitions and specialist findings rather than duplicating them. Keep proposed and agreed choices distinct.

Choose a next milestone that produces useful evidence or a working outcome; it need not be a new event.

### 5. Choose and perform the next step

Select the workflow by capability, inputs, access, and scope—not name alone. Explain the next action briefly and continue in the same conversation.

| Need now | Preferred workflow | Required bounded work |
| --- | --- | --- |
| Missing or changed setup | `analytics-setup` | Resolve only necessary setup items and save them. |
| Unclear metric/event meaning or evidence plan | `analytics-requirements` | Refine success, exclusions, identity, and acceptance criteria; preserve Proposed versus Agreed. |
| Agreed contract needs code | `analytics-implement` | Trace the real trigger, use current SDK documentation, emit through the canonical route, and test. |
| Tracking correctness or receipt uncertain | `analytics-verify` | Exercise the real journey and independently inspect every selected destination. |
| Feature or tool changed | `analytics-maintain` | Compare intent, plan, implementation, and evidence; update and verify affected paths. |
| Customer motivation uncertain | Research or bounded investigation | Keep observations and hypotheses distinct. |
| Business pattern needs explanation | Analysis capability | Preserve reproducible calculations, data-fitness limits, and competing explanations. |
| Sources need joining or modeling | Data or engineering capability | Deliver an agreed, validated flow within permission. |
| Recurring decision needs reporting | Reporting capability | Produce a source-backed report using shared definitions. |
| Evidence supports an intervention | Product, experiment, or coding capability | Specify the change, population, hypothesis, measures, guardrails, and evaluation before implementation. |
| Intervention has observations | Evaluation or analysis capability | Report results, uncertainty, guardrails, and the next decision. |

An unavailable workflow is not a dead end: perform the bounded step when available tools and evidence can meet its requirements. Otherwise return the precise missing input or capability. Never fabricate an invocation, SDK, approval, binding, or passing result.

For new measurement without scope, propose one business question, one meaningful event, and the destinations needed to answer it. Agree positive and negative cases. Reuse existing tracking and never silently drop a required destination.

For analysis, inspect definitions, coverage, grain, duplicates, joins, and time windows. Association does not establish causation. For interventions, planning is not launching, and not every bug fix needs an experiment.

## Verification and handover

Inspect each workflow result, source revision, limits, and next action before using it. A completed document is not proof that a system works. Separate implementation success, trustworthy measurement, and business impact.

Evaluate impact only against agreed definitions, exposure, observation window, baseline or comparison, and guardrails. Record uncertainty and plausible alternatives. Do not claim impact or start monitoring when observations are insufficient.

Save to recorded locations, retain real IDs and paths, read back writes, and verify links. Report unavailable readback or partial writes and check for an existing record before retrying.

Maintain one progress section in the index or linked progress record: updated time, goal and scope, completed work and evidence, open decisions, blockers and owners, and one next action. On resume, reconcile it with current records and code. Return the strategy link, substantive changes, evidence limits, and next action.

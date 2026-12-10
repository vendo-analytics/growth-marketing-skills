---
name: research
description: Investigate a question against high-trust primary sources and capture the findings as a Markdown file in the repo. Use when the user wants a topic researched, docs or API facts gathered, or reading legwork delegated to a background agent.
---

# Research

## Tools and access

Tool names are host examples; use equivalent capabilities and report missing access explicitly.

| Capability | Typical tools | Usage |
| --- | --- | --- |
| Primary-source research — required | `WebSearch`, `FetchURL`, `Read`, `Grep` | Retrieve owning documentation, source code, specs, or first-party APIs. |
| Report write — required for a saved report | `Write`, `Edit` | Save one cited Markdown report in the established location. |
| Background research — optional | Host delegation capability | Use only for independent authorized work while parent work continues. |

Answer a bounded research question directly. Use a background agent only for an independent research branch when useful parent work can continue and delegation is permitted. Pass the question and relevant source pointers rather than full conversation history.

The research workflow:

1. Investigate the question against **primary sources** — official docs, source code, specs, first-party APIs — not a secondary write-up of them. Follow every claim back to the source that owns it.
2. Write the findings to a single Markdown file, citing each claim's source.
3. Save it where the resource index says research belongs, if a resource index exists. Otherwise save it where the repo already keeps such notes, matching the existing convention; if there is none, put it somewhere sensible and say where.

## Verification and handover

Read back the report and verify that every material claim cites retrieved primary material. Return the actual path, findings, source limitations, and next action.

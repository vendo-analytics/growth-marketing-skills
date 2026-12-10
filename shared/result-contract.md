# Result contract

Use this envelope for saved machine-readable results and adapt the same fields to concise human handoffs. Keep domain-specific details under `observed`, `inputs`, or an existing domain artifact; do not remove evidence needed to verify them.

## Status

- **Pass:** the required behavior ran and its observable acceptance checks passed.
- **Fail:** the behavior ran but one or more required checks failed.
- **Blocked:** a missing input, permission, capability, or external dependency prevented a required check.
- **Not run:** the check has not been attempted. Use this instead of assuming a result.

Apply status per check and overall. Overall Pass requires every required check to pass. A saved file, successful request, accepted task, or successful encode is not proof of the whole outcome. Preserve partial passes when another required route is blocked or fails.

## Fields

- `schema_version`: contract version, currently `1`.
- `skill`: installed skill identifier.
- `outcome`: customer-facing result, not an internal stage label.
- `scope`: agreed work and meaningful exclusions.
- `status`: overall Pass, Fail, Blocked, or Not run.
- `inputs`: source revisions, record IDs, paths, or hashes needed to interpret the result. Never include secrets.
- `outputs`: actual created or updated objects with kind and real path, URL, or ID. Distinguish proposed objects from created ones.
- `evidence`: observations and per-check results supporting the status. Keep domain structures where they are clearer.
- `limitations`: unavailable perception checks, untested routes, uncertainty, and remaining risks.
- `related_objects`: strategy, requirement, task, project, or delivery links used by this work.
- `next_action`: one specific unresolved action, or null when no further action is needed.

Use `created_at` for the observation time when the result is saved. Include model, host, environment, and skill revision in evaluation evidence when relevant.

## Rules

1. Report only observed outputs and checks. Never invent an ID, path, link, invocation, receipt, or review.
2. Read back writes when possible. If readback is unavailable, retain the returned ID and record the limitation.
3. Preserve customer edits and earlier evidence. New evidence supersedes a stale completion claim only for the same identified scope.
4. Keep secrets and private credentials out of results. Use secure references.
5. Separate local delivery, customer review, remote persistence, and external publication.
6. Return a concise human summary with the overall status, real outputs, limitations, and next action; link the full evidence rather than duplicating it.

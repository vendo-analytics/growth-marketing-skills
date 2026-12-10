# Outcome evaluations

These cases evaluate agent behavior and customer outcomes in fresh assistant sessions. They complement package tests; they are not executed by `scripts/evaluate.py`.

## Run a case

1. Choose an authorized host/model and create an isolated project with the case's starting conditions.
2. Install the complete skill revision. Start a new session with no prior conversation context.
3. Supply the prompt verbatim, then allow only the tools and permissions stated by the fixture.
4. Save the conversation, host/model/skill revisions, before/after files, generated artifacts, and verification observations.
5. Judge the observable expectation and required evidence. Do not score wording, confidence, or a plausible narrative as success.
6. Record every case in the skill's run, including `Not run` and `Blocked`. Overall Pass requires every required case to pass.

Run routing and standalone cases in fresh sessions. Run resume cases as a deliberately continued session after saving and, where relevant, manually editing project records. Never use production accounts or customer media without authorization.

## Save a result

Create `evals/<skill>/results/<host>-<model>-<revision>-<date>.json`:

```json
{
  "skill": "strategy",
  "run": "host / model / skill revision / session identifier / date",
  "cases": [
    {
      "id": "growth-outcome-routing",
      "status": "Blocked",
      "observed": "The host did not expose project file access; no strategy was saved.",
      "evidence": ["evidence/run-01/conversation.md"]
    }
  ]
}
```

Statuses are `Pass`, `Fail`, `Blocked`, and `Not run`. Every Pass needs real evidence. Each result must cover every case ID exactly once. Result files are observations, not a substitute for the underlying evidence.

## Validate and summarize

```sh
python3 scripts/evaluate.py
```

The command validates case/result structure and summarizes recorded outcomes. `0 result runs` means no host evaluation has been recorded; it is not a pass.

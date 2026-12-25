---
name: ai-project-checklist
description: Run a stage-gate readiness checklist for an AI project across five stages (Before you start, After the trial, Before real work depends on it, While a small group uses it, Once everyone uses it). Separates hard privacy/security blockers from consciously accepted risks and produces a documented Continue / Fix / Stop gate decision. Use before moving any AI project to the next stage.
---

# Run the AI project stage-gate checklist

Guide the user through the right stage of the five-stage AI project checklist so they make an explicit, documented **Continue, Fix, or Stop** decision before advancing.

## Principles

- Work through **one stage at a time** (Stages 1–2 = Trial; Stages 3–4 = Pilot; Stage 5 = Daily use).
- Any unchecked box is either **a task to fix** or **a risk accepted on purpose** — record which.
- **Hard stop rule:** privacy, security, and legal permission boxes are NOT optional risks to accept — they must be fixed before advancing.
- Ask **at most 3 questions per round**; keep low-risk small jobs lightweight.

## Workflow

### 1. Identify the current gate
Ask which stage decision the user is preparing for:
1. **Before you start** (approving a trial)
2. **After the trial** (deciding whether to pilot)
3. **Before real work depends on it** (clearing a pilot to touch live work)
4. **While a small group uses it** (deciding whether to roll out broadly)
5. **Once everyone uses it** (auditing ongoing daily operations)

### 2. Walk through that stage's checklist items
Verify each item for the chosen stage with concrete evidence (not assumptions):

- **Stage 1 — Before you start (9 checks):** 2-sentence problem without mentioning AI; root cause & simpler fixes reviewed; single named owner; baseline measured; pass/stop thresholds written; data & legal permission confirmed (**hard gate**); risks & detection listed; frontline staff involved; trial time & budget cap set.
- **Stage 2 — After the trial (6 checks):** compared against starting numbers; tested on realistic awkward examples; frontline user feedback collected; failure modes & human noticeability known; full 1-year running cost estimated (including checking time); lessons & decision recorded.
- **Stage 3 — Before real work depends on it (7 checks):** system connections planned/built; least-privilege access applied (**hard gate**); privacy & security duties checked (**hard gate**); human approval points defined; outage fallback ready; post-trial budget/time funded; staff briefed on workflow changes.
- **Stage 4 — While a small group uses it (6 checks):** skeptics included in pilot group; trained on real work; single easy issue-reporting channel actively monitored; same baseline metrics re-measured; switch-off & rollback tested; widen/fix/stop decision made.
- **Stage 5 — Once everyone uses it (6 checks):** named owner with allocated time; scheduled review dates triggering fixes; new-starter onboarding updated; prompts/settings/changes documented; retirement triggers agreed; lessons carried to next project.

### 3. Record the stage-gate decision
Classify every gap as:
- **Hard blocker** (privacy/security/permission — must resolve before continuing)
- **Fix before moving on** (with owner and target date)
- **Accepted risk** (explicitly acknowledged by the owner)

## Output: Stage-Gate Readiness Record

Deliver a clean Markdown record containing:
1. **Stage & Gate Outcome** (`Continue`, `Fix first`, or `Stop`)
2. **Checked vs. Open Items Table** (`Item | Status | Classification | Owner | Evidence / Notes`)
3. **Hard Blockers** (if any)
4. **Decision Log Line** (`Date | Decision | Rationale | Approved by`)

## Attribution & companion guide

Companion guide: [The AI project checklist](https://cby-studio.vercel.app/guide-ai-project-checklist) (CBY Studio). Adapted from Australian Government Digital Transformation Agency POC-to-Scale readiness checklist (CC BY 4.0); no government endorsement implied.

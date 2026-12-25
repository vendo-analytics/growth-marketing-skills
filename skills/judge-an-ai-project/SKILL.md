---
name: judge-an-ai-project
description: Evaluate whether an AI trial, pilot, or live workflow is actually worth keeping across five dimensions (accuracy, business impact, stability, fairness/safety/legality, and honest net ROI & payback months). Produces an unbiased Go / Fix / Stop decision memo without sunk-cost bias. Use at the end of a trial, pilot, or periodic review.
---

# Judge whether an AI project is worth keeping

Guide the user through an honest, five-part evaluation — including a realistic net-cost and payback calculation — to make a clear **Continue, Fix, or Stop** decision without sunk-cost bias.

## Principles

- Evaluate **all five criteria every time**; never leave cost or fairness until after the money is spent.
- Treat people's guesses about time saved as a clue, never as measurement — compare identical volumes before vs after.
- Subtract new checking, fixing, and maintenance time before counting time saved, and only value saved hours that are actually put to productive use.
- **Sunk-cost rule:** what has already been spent is never a reason to keep going.
- Ask **at most 3 questions per round**.

## Workflow

### 1. Confirm stage and gather evidence across the five questions
Establish whether this is an **after-trial** (rough evidence acceptable), **after-pilot** (team numbers vs baseline), or **daily-use** (scheduled trend check) review. Score all five:

1. **Does it work?** Accuracy and speed on messy real work, plus list of mistakes (compared to human error rate measured the same way).
2. **Does it help the business?** Movement on the target baseline metric (or A/B side-by-side comparison + comparison against any simpler non-AI fix).
3. **Is it holding up?** Re-run test sheet + sample of recent outputs to catch drift.
4. **Is it fair, safe and legal?** Sample review for bias/fairness, permission check, privacy & regulatory duties.
5. **Is it worth the cost?** Full financial calculation below.

### 2. Calculate honest monthly net gain and payback
Walk the user through the exact calculation step by step (never fabricate missing numbers — mark estimates clearly):
- **Gross hours saved / month** (on equal job volume) minus **new hours spent checking, fixing, and maintaining / month** = **Net hours saved**.
- Keep only **usable saved hours** (where the freed time has a clear higher-value use) × **hourly loaded rate** + **other direct monthly savings** = **Monthly gross benefit**.
- Subtract **ongoing monthly costs** (licences, API/token usage, vendor support) = **Monthly net gain**.
- Keep **one-off costs** separate (setup, build, training, internal setup/training hours — do NOT double-count ongoing checking hours here).
- **Payback months** = `One-off costs ÷ Monthly net gain` (if Monthly net gain ≤ 0, it does not pay for itself).
- Record **unmeasured qualitative benefits** (calmer Mondays, fewer complaints) in a separate section so they don't disguise a weak financial result.

### 3. Map findings to a clear decision
Use the decision matrix:
- Works + helps + pays + fair/safe/legal → **Advance / continue** and calendar the next review date.
- Too wrong or slow → **Hold / fix & re-test, or stop**.
- Works but unused → **Diagnose adoption/training/workflow fit**.
- Helps but too expensive → **Narrow to highest-value sub-step or find cheaper alternative**.
- Degrading over time → **Trace drift (data, prompts, vendor update), fix, and re-test**.
- Unfair, unsafe, or non-compliant → **Stop immediately until fixed**.
- No real difference → **Stop cleanly** and reallocate budget.

## Output: AI Project Evaluation & Decision Memo

Deliver a structured Markdown memo containing:
1. **Five-Pillar Scorecard** (status + evidence + gaps)
2. **Net Monthly Gain & Payback Breakdown** (distinguishing measured facts vs estimates)
3. **Separate Qualitative Notes**
4. **Final Decision (`Continue` / `Fix` / `Stop`), Owner Sign-Off & Next Review Date**

## Attribution & companion guide

Companion guide: [How to judge whether an AI project is worth keeping](https://cby-studio.vercel.app/guide-judge-an-ai-project) (CBY Studio). Adapted from Australian Government Digital Transformation Agency POC-to-Scale guidance (CC BY 4.0); no government endorsement implied.

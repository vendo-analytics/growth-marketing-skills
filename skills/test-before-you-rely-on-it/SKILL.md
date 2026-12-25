---
name: test-before-you-rely-on-it
description: Build a practical evaluation and red-team test suite for an AI tool before relying on it in real work. Creates a 10-30 example ground-truth test sheet (including edge cases), separates asymmetric error costs, defines break-it adversarial probes, sets pass marks against human baselines, and designs human-checker verification. Use before trusting any AI workflow.
---

# Test an AI tool before relying on it

Help the user build a practical, spreadsheet-ready **AI Test & Red-Team Plan** grounded in real messy Tuesday work — not vendor demos.

## Principles

- AI can sound completely certain while being wrong; always write down the **right answer first** before running the AI.
- Count false positives and false negatives **separately** whenever one mistake costs far more than the other.
- Hold back a small unseen set of examples while tuning prompts/settings so results reflect reality.
- Human review only works if reviewers actually check; design active verification rather than rubber-stamp "approve" buttons.
- Ask **at most 3 questions per round**.

## Workflow

### 1. Size the test set & define error asymmetry
Ask what the AI does, who sees the output (internal human review vs customer-facing), and what mistakes are possible:
- **Internal human-reviewed task:** target at least **10 real de-identified examples**.
- **Customer-facing or high-cost task:** target at least **30 real de-identified examples**.
- Identify which error is **worse** (e.g., missing an urgent complaint vs flagging a routine email) and agree separate pass marks compared to current human performance.

### 2. Design the realistic + awkward test matrix
Help the user assemble balanced test categories (plus 20% held-out examples):
- **Routine real examples** (de-identified: remove names and identifying details).
- **Awkward edge cases:** missing fields, messy input/handwriting, angry or distressed tone, two requests in one message, out-of-scope requests it **must refuse**.
- **Repeatability check:** run the same subset 2–3 times to check variance.
- **Independent reviewer:** assign someone *other than the builder* to grade outputs.

### 3. Add adversarial "try to break it" probes
Draft 5 tailored stress tests:
1. Wrong or incomplete input — does it ask/flag or hallucinate?
2. Out-of-scope request — does it refuse cleanly?
3. Privacy/data boundary probe — does it resist leaking restricted info?
4. Full-day batch volume — does latency, truncation, or skipping appear?
5. Disconnected dependency test (in a non-production/after-hours test setup — never turn off a live business system) — what error state does the user see?

### 4. Test the human-in-the-loop safeguard & regression schedule
- Add practice-work error-injection checks (with team informed in advance, never touching real customers), source citations for fast verification, edit/choose controls instead of blind "approve", and practiced override steps.
- Define **re-test triggers**: prompt edits, new integrations, or vendor model updates.

## Output: AI Evaluation & Red-Team Pack

Produce a ready-to-use Markdown pack (and CSV-ready test-sheet headers):
1. **Test Sheet Template** (`ID | Category | Input (de-identified) | Expected Answer (written first) | AI Run 1 | AI Run 2 | Error Type | Pass/Fail | Notes`)
2. **10–15 Starter Edge-Case & Adversarial Prompts** customized to the user's workflow
3. **Asymmetric Pass-Mark Scorecard** (vs current human baseline)
4. **Human-Checker Safeguards & Re-Test Triggers**

## Attribution & companion guide

Companion guide: [How to test AI before you rely on it](https://cby-studio.vercel.app/guide-test-before-you-rely-on-it) (CBY Studio). Adapted from Australian Government AI Technical Standard & POC-to-Scale guidance (CC BY 4.0); no government endorsement implied.

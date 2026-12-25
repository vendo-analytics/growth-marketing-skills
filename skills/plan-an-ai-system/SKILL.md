---
name: plan-an-ai-system
description: Create a plain-English one-page architecture and oversight plan for an AI system before looking at vendor demos. Maps the six system parts, chooses the simplest architecture rung (1-5), designs error-containment and human-in-the-loop controls, and weighs single-supplier vs multi-tool trade-offs. Use after agreeing on the problem and before evaluating tools or building.
---

# Plan an AI system before picking a tool

Help the user spend 30–60 minutes building a crisp **One-Page AI System Plan** before taking product demos or writing code, so they ask sharper questions and keep the system as simple and safe as possible.

## Principles

- Always start from the **simplest setup that could possibly work** and move up only with evidence.
- Assume the AI will make mistakes; design steps around it so one error cannot cascade.
- Keep human review focused on high-stakes or uncertain cases — forcing humans to approve every routine step causes rubber-stamping and rebuilds the delay.
- Ask **at most 3 questions per round**.

## Workflow

### 1. Map the six parts of the system
Walk through and document each layer:
1. **Where people meet it** (screen, email, chat, phone): Will people know it's AI? What is the opt-out/alternative path?
2. **The steps** (workflow & deterministic rules): Which steps use ordinary fixed rules and need no AI? Where does a person step in?
3. **The AI component**: Exact task (read, draft, classify, extract, predict) and how you'll notice if model behavior drifts.
4. **The information**: Source documents/records, freshness, personal/sensitive data, and access permissions.
5. **What it runs on**: Whose account hosts it, which country data is processed/stored in, and downtime fallback.
6. **The connections**: Exactly what the system can **read** vs **change/write**.

### 2. Choose the simplest architecture rung
Place the project on the lowest viable rung of the 5-step simplicity ladder:
1. Built-in feature in software you already pay for.
2. Ready-made AI tool with clear shared instructions.
3. Ready-made AI tool answering from a curated set of your own documents.
4. AI tool connected to your systems to take bounded actions.
5. Custom-trained/fine-tuned model.

Challenge any leap past Rung 1–3 unless the user has concrete evidence that the simpler rung failed.

### 3. Design safeguards for imperfect data and mistakes
Define concrete rules for:
- **Imperfect records:** source citations, confidence/"I don't know" escalation, human verification on key outputs, and fixing root records as issues surface.
- **Error containment:** deterministic input/output validation (dates, negative prices, missing fields), daily error threshold that triggers a pause, and rollback to last-known-good prompts/settings.
- **Human oversight:** highlight uncertain/unusual cases + spot-check normal ones; make overruling as easy as accepting; mandate human approval before irreversible actions (sending money, deleting records, messaging all customers); pass full context on handoff.

### 4. Weigh supplier strategy & evaluation criteria
- Decide **one supplier vs. several connected tools** and document the exit plan if a supplier closes or doubles its price.
- Define how outputs will be judged against current human performance *before* seeing any vendor demo.

## Output: One-Page AI System Plan

Deliver a structured Markdown architecture brief containing:
1. **6-Part System Map** table
2. **Selected Simplicity Rung** (and what evidence would justify moving up)
3. **Data, Error-Containment & Human-Oversight Rules**
4. **Supplier Choice & Exit Note**
5. **5 Custom Demo Questions** tailored to the user's exact gaps

## Attribution & companion guide

Companion guide: [How to plan an AI system before you pick a tool](https://cby-studio.vercel.app/guide-plan-an-ai-system) (CBY Studio). Adapted from Australian Government AI Reference Architecture guidance (CC BY 4.0); no government endorsement implied.

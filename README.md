# Growth Marketing Skills

Open-source, portable **SKILL.md** workflows for AI agents and coding assistants — built and maintained by [Vendo](https://vendodata.com/skills).

Every skill in this repository is vendor-neutral and works with **Claude Code**, **Codex**, **Cursor**, **Antigravity**, or any assistant that reads standard `SKILL.md` files. You can also run any skill directly inside [Vendo](https://app.vendodata.com) connected to your live marketing and analytics data.

---

## Quick install (Claude Code)

Add the marketplace once, then install whichever plugin bundle you want:

```bash
claude plugin marketplace add vendo-analytics/growth-marketing-skills

claude plugin install growth@vendo
claude plugin install measurement@vendo
claude plugin install search-ads@vendo
claude plugin install ai-adoption@vendo
```

## Manual download / other assistants

Clone the repository or copy any individual skill folder from `skills/<skill-name>/` into your agent's skills directory (for example `.agents/skills/` or `.claude/skills/`):

```bash
git clone https://github.com/vendo-analytics/growth-marketing-skills.git
```

---

## Available skills

### Strategy & research
| Skill | Folder | Guide | What it does |
|---|---|---|---|
| **Strategy** | [`skills/strategy`](skills/strategy) | [Overview](https://vendodata.com/skills/strategy) | Turn a business ambition into an evidenced plan and move the next useful piece of work forward. |
| **Growth Agent** | [`skills/growth`](skills/growth) | [Overview](https://vendodata.com/skills/growth) | Learn the business, customers, and competitors, then route and execute prioritized growth work. |
| **Primary-Source Research** | [`skills/research`](skills/research) | [Overview](https://vendodata.com/skills/research) | Investigate market, competitor, API, or technical questions against high-trust primary sources. |

### Tracking & data quality
| Skill | Folder | Guide | What it does |
|---|---|---|---|
| **Measurement Agent** | [`skills/measurement`](skills/measurement) | [Overview](https://vendodata.com/skills/measurement) | Coordinate end-to-end analytics work from goals to verified event tracking. |
| **Analytics Setup** | [`skills/analytics-setup`](skills/analytics-setup) | [Overview](https://vendodata.com/skills/analytics-setup) | Record tools, platforms, permissions, and conventions in a shared resource index. |
| **Analytics Requirements** | [`skills/analytics-requirements`](skills/analytics-requirements) | [Overview](https://vendodata.com/skills/analytics-requirements) | Turn measurement outcomes into clear, documented tracking plans and event contracts. |
| **Analytics Implementation** | [`skills/analytics-implement`](skills/analytics-implement) | [Overview](https://vendodata.com/skills/analytics-implement) | Implement or repair agreed analytics instrumentation in web or native codebases. |
| **Analytics Verification** | [`skills/analytics-verify`](skills/analytics-verify) | [Overview](https://vendodata.com/skills/analytics-verify) | Verify analytics tracking end-to-end from real user interactions to final destination receipt. |
| **Analytics Maintenance** | [`skills/analytics-maintain`](skills/analytics-maintain) | [Overview](https://vendodata.com/skills/analytics-maintain) | Audit measurement drift and keep tracking aligned as features and tools evolve. |

### Acquisition & creative
| Skill | Folder | Guide | What it does |
|---|---|---|---|
| **Search Ads Agent** | [`skills/search-ads`](skills/search-ads) | [Overview](https://vendodata.com/skills/search-ads) | Route Google Ads and Microsoft Advertising reviews and structured campaign builds. |
| **Google Ads Review** | [`skills/google-ads-review`](skills/google-ads-review) | [Overview](https://vendodata.com/skills/google-ads-review) | Run a read-only audit across Search, Shopping, Performance Max, Display, and Video campaigns. |
| **Search Campaign Builder** | [`skills/campaign-builder`](skills/campaign-builder) | [Overview](https://vendodata.com/skills/campaign-builder) | Plan new Search and Shopping campaigns and output paused, import-ready campaign files. |

### Workspace & operations
| Skill | Folder | Guide | What it does |
|---|---|---|---|
| **Onboarding** | [`skills/onboarding`](skills/onboarding) | [Overview](https://vendodata.com/skills/onboarding) | Build a resumable growth workspace with preferences, context, competitors, goals, and initial initiatives. |

### AI adoption & delivery (CBY Studio)
| Skill | Folder | Guide | What it does |
|---|---|---|---|
| **Choose a First AI Project** | [`skills/choose-a-first-ai-project`](skills/choose-a-first-ai-project) | [Guide](https://cby-studio.vercel.app/guide-choose-a-first-ai-project) | Score 2–3 painful workflows, check simpler non-AI fixes, and write a One-Page AI Project Brief. |
| **Ten Parts of an AI Project** | [`skills/ten-parts-of-an-ai-project`](skills/ten-parts-of-an-ai-project) | [Guide](https://cby-studio.vercel.app/guide-ten-parts-of-an-ai-project) | Audit all ten operational dimensions against Trial, Pilot, or Daily Use readiness and spot the #1 gap. |
| **Plan an AI System** | [`skills/plan-an-ai-system`](skills/plan-an-ai-system) | [Guide](https://cby-studio.vercel.app/guide-plan-an-ai-system) | Map the six system parts, pick the simplest architecture rung (1–5), and design oversight rules before demos. |
| **Four Ways to Bring in AI** | [`skills/four-ways-to-bring-in-ai`](skills/four-ways-to-bring-in-ai) | [Guide](https://cby-studio.vercel.app/guide-four-ways-to-bring-in-ai) | Compare Switch-on, Build-assistant, Buy-service, and Add-to-process paths with a tailored safety checklist. |
| **Buy AI Without Lock-In** | [`skills/buy-ai-without-lock-in`](skills/buy-ai-without-lock-in) | [Guide](https://cby-studio.vercel.app/guide-buy-ai-without-lock-in) | Draft a half-page vendor brief, 9 written due-diligence questions, exit clauses, and red-flag checks. |
| **AI Project Checklist** | [`skills/ai-project-checklist`](skills/ai-project-checklist) | [Guide](https://cby-studio.vercel.app/guide-ai-project-checklist) | Run a 5-stage readiness gate separating hard privacy/security blockers from consciously accepted risks. |
| **Run an AI Trial** | [`skills/run-an-ai-trial`](skills/run-an-ai-trial) | [Guide](https://cby-studio.vercel.app/guide-run-an-ai-trial) | Design a time-boxed Trial → Pilot charter with pre-registered pass/stop marks and safe de-identified data. |
| **Test AI Before Relying on It** | [`skills/test-before-you-rely-on-it`](skills/test-before-you-rely-on-it) | [Guide](https://cby-studio.vercel.app/guide-test-before-you-rely-on-it) | Build a 10–30 example ground-truth test sheet, adversarial break-it probes, and human-checker tests. |
| **Judge an AI Project** | [`skills/judge-an-ai-project`](skills/judge-an-ai-project) | [Guide](https://cby-studio.vercel.app/guide-judge-an-ai-project) | Evaluate all 5 pillars plus honest net monthly gain and payback months for a clear Continue / Fix / Stop call. |
| **Put AI Into Daily Use** | [`skills/put-ai-into-daily-use`](skills/put-ai-into-daily-use) | [Guide](https://cby-studio.vercel.app/guide-put-ai-into-daily-use) | Build a staged rollout, pre-access permission audit, monitoring cadence, incident rollback, and shutdown plan. |

---

## Explore the full catalogue

Browse all 71 skills (available and upcoming roadmap) at **[vendodata.com/skills](https://vendodata.com/skills)**.

## Evaluations & Result Contract

- [`shared/result-contract.md`](shared/result-contract.md) & [`shared/result-contract.schema.json`](shared/result-contract.schema.json) — shared structured handoff contract for portable skills.
- [`evals/`](evals/) & [`scripts/evaluate.py`](scripts/evaluate.py) — structural and contract evaluation suite.

## License

MIT © 2026 Vendo. See [LICENSE](LICENSE).

## More from Vendo

- [Vendo Marketing Data Platform](https://vendodata.com)
- [Vendo Skill Library](https://vendodata.com/skills)
- [Vendo Open Source Hub](https://vendodata.com/open-source)

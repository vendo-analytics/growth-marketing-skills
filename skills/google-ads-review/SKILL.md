---
name: google-ads-review
description: Review a Google Ads account across every campaign type and find the spend that is not working, gaps in conversion tracking, and the next actions. Use for a Google Ads health check, account audit, performance review, or questions such as "is our Google Ads spend working?". Read-only; it recommends changes and never makes them.
---

# Review a Google Ads account

Give the customer a short, evidence-backed view of their Google Ads account: what it spends, what that spend returns, what looks wrong, and what to do next. Review the campaign types the account actually runs; do not assume Search keywords exist.

## Tools and access

Tool names are host examples; use equivalent capabilities and report missing access explicitly.

| Capability | Typical tools | Usage |
| --- | --- | --- |
| Google Ads performance data — required | A warehouse query tool, a Google Ads connector, or an exported report | Daily rows by campaign, campaign type, ad group, product and keyword where available, with cost, clicks, impressions, conversions, conversion value and currency. |
| Records — conditional | `Write`, `Edit`, or the host's document tool | Save the review where the customer keeps reports. |

The review is read-only. Never change bids, budgets, keywords, campaigns, products or conversion settings, even when a change looks obvious.

## Workflow

### 1. Agree the scope

Use the customer's period and goal when given. Otherwise review the last 30 complete days (exclude today) and compare them with the 30 days before. Use a target cost per conversion or return on ad spend only when the customer gives one; never invent a target.

### 2. Check the data before judging it

Find the account's performance data and confirm, before any analysis:

- The date range covered, and the newest day. Say so when the data stops before the period ends.
- The campaign types present: Search, Shopping, Performance Max, Display, Video and others.
- The reporting currency.
- Whether conversions are recorded at all.

If the account spent money in the period but recorded no conversions anywhere, make that the first finding: conversion tracking is missing, broken, or not reaching this data. Do not calculate cost per conversion or return on ad spend from zero conversions, and do not treat every campaign as failing; the measurement is what is missing.

### 3. Summarise the account

Report spend, clicks, impressions, click-through rate, cost per click, conversions, cost per conversion, conversion value and return on ad spend for the period and the comparison period. Leave a figure out when its inputs are missing, and say why.

### 4. Review by campaign type and campaign

For each campaign type and each campaign with material spend, show its share of spend and its efficiency. Flag:

- Campaigns with spend and no conversions, when the account records conversions elsewhere.
- Campaigns whose cost per click is far above or below the account's typical level. Very cheap clicks in volume, especially in Performance Max or Display, can mean low-quality placements or traffic.
- Campaigns that stopped spending during the period, and campaigns new in the period.
- Spend concentrated in one campaign or market.

### 5. Shopping products

When product rows exist, list the products with the most spend and no conversions, and the products that return the most conversion value. Work at product level only when there is enough data to separate a product from noise.

### 6. Search keywords

Only when the account has Search keyword rows. Per keyword and match type, with conversions and a target cost per conversion (the customer's, otherwise the account's blended cost per conversion for the period, stated as such):

- **Pause candidate:** no conversions and many clicks or material spend.
- **Lower bid candidate:** cost per conversion well above the target.
- **Keep:** at least one conversion at or below the target.
- **Review:** too little data to judge.

Without keyword rows, say the account runs no Search keywords in the period, or that keyword data is not available, and skip this step.

### 7. Rank the findings

Order findings by the money at stake in the period. For each, give the evidence (the numbers, period and currency), what it may mean, a recommended action, and your confidence. Association is not cause: say "may" when the data cannot prove the reason.

## Verification and handover

Before reporting, check that every figure comes from a query or report you actually ran, uses one currency, and covers the stated period. Recompute any total you quote from its parts.

Lead with a one-line verdict, then the data check, the account summary, the ranked findings, what was skipped and why, and at most three questions for the customer. Save the review where the customer keeps reports when you have that access, and return its link. Recommend changes only; making them needs the customer's own action or a separate, explicitly approved change.

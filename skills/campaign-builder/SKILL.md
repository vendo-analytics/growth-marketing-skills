---
name: campaign-builder
description: Plan new paid search and shopping campaigns for Google Ads and Microsoft Advertising (Bing) with keywords, ads, a maximum bid per click and a daily budget, and produce import files that create them paused. Use when the customer wants new Search or Shopping campaigns, keyword lists, ad copy, or the same campaigns on Bing. It never launches or changes a live account.
---

# Build new search and shopping campaigns

Turn the customer's offer and limits into campaigns they can review, import and switch on themselves. Every campaign is created paused. The customer launches it.

## Tools and access

Tool names are host examples; use equivalent capabilities and report missing access explicitly.

| Capability | Typical tools | Usage |
| --- | --- | --- |
| Website and product pages — required | A web fetch tool, the store's product data | Read the pages the ads will send people to and the products they sell. |
| Advertising data — conditional | A warehouse query tool, a Google Ads connector, or an exported report | Check existing campaigns, the account currency and conversion tracking. |
| Files — required | `Write`, `Edit`, or the host's file tool | Write the import files and the plan. |

This skill never creates, launches or edits campaigns in a live account, and never adds a payment method. Launching spends the customer's money, so only the customer does it.

## Workflow

### 1. Agree the brief

Confirm, asking no more than three questions at a time:

- What to advertise: products or categories, and the landing page for each.
- Where: countries, languages and the currency of each ad account. Quote every amount in that currency; when the customer gives an amount in another currency, ask which one they mean.
- Limits: the daily budget and the maximum bid per click. Ask whether the budget is the total across platforms or per platform; propose a split when it is a total.
- Platforms and campaign types: Search on Google, Search on Microsoft Advertising, Shopping on Microsoft Advertising.

Read the website before asking; do not ask for what the pages already say.

### 2. Check readiness

Before building, check and report:

- **Conversion tracking.** If the account records no conversions, say so first: new campaigns will spend without showing what they return. Use manual bidding (below); never an automated strategy that needs conversions.
- **Existing campaigns.** List campaigns that already target the same products or keywords, and say how the new ones avoid competing with them.
- **Microsoft Advertising.** An ad account is needed for Search. Shopping also needs a Microsoft Merchant Center store with a verified domain and an approved product feed.

### 3. Build the Search campaigns

- One Search campaign per platform and country. Name them `<Brand> | Search | <Theme> | <Country>`.
- Ad groups by one tight theme each (one product type or one intent), with 5 to 20 keywords.
- Keywords in exact and phrase match only. Broad match spends unpredictably under a hard bid cap, so leave it out unless the customer asks.
- A campaign-level negative keyword list: jobs, free, cheap or second-hand when they do not fit, competitor names unless the customer wants them, and any term the website does not sell.
- One responsive search ad per ad group: up to 15 headlines of at most 30 characters, up to 4 descriptions of at most 90 characters, two display paths of at most 15 characters, and a final URL you read and checked. Use only claims the website makes; never invent prices, offers or delivery times.

### 4. Set the budget and bid controls

- **Bidding:** manual cost per click. Set every ad group's default maximum bid, and every keyword bid you set, at or below the agreed maximum. On Google, turn off enhanced bidding adjustments.
- **Budget:** a daily budget per campaign. The campaigns' budgets add up to no more than the agreed daily total.
- **Networks:** search only. On Google, turn off the Display Network and search partners at first. On Microsoft Advertising, choose the narrowest search network option available.
- **Locations:** target people in the chosen countries, not people interested in them.
- **Status:** every campaign, ad group, keyword and ad is paused.

Tell the customer plainly that both platforms may spend up to twice the daily budget on a single day, while keeping the month within about 30.4 times the daily budget. A hard daily stop needs an automated rule or script in the account.

### 5. Shopping on Microsoft Advertising

When the customer wants product listing ads on Bing:

1. List the prerequisites and who does each: create the Merchant Center store, verify the domain, and submit the product feed (from Google Merchant Center import, the store platform's Microsoft channel, or a feed file).
2. Specify the Shopping campaign: store, country, daily budget, manual bid per click at or below the maximum, one product group for all products to start, and the products to exclude.
3. Say that the campaign can be created only after the feed is approved, and that it starts paused.

### 6. Write the import files

Write one file per platform, with column names exactly as the platform's desktop editor uses them:

- **Google Ads Editor:** a CSV with rows for campaigns, ad groups, keywords, negative keywords and responsive search ads, using columns such as `Campaign`, `Campaign Type`, `Networks`, `Budget`, `Bid Strategy Type`, `Campaign Status`, `Ad Group`, `Max CPC`, `Ad Group Status`, `Keyword`, `Criterion Type`, `Final URL`, `Headline 1` to `Headline 15`, `Description 1` to `Description 4`, `Path 1`, `Path 2` and `Status`.
- **Microsoft Advertising:** Microsoft Advertising Editor and the web interface import Google Ads campaigns and Google Ads Editor files. Use the same file, then check bids, budgets, networks and locations after import, because imports can map settings differently.

When unsure of a column name, tell the customer to export one existing campaign from the editor and match its columns.

## Verification and handover

Before handing over, check that:

- Every bid is at or below the agreed maximum, and the budgets add up to no more than the agreed daily total.
- Every headline, description and path is within its character limit, and no keyword is duplicated within an ad group.
- Every final URL was read and returned a page.
- Every row in the files has a paused status.

Hand over the plan (brief, readiness findings, structure, controls and the expected overspend rule), the import files, the import steps for each platform, and a launch checklist: import, review in the editor, confirm conversion tracking, then the customer switches the campaigns on. Finish with what to watch in the first 7 days: spend against budget, average cost per click against the cap, search terms that need negatives, and conversions.

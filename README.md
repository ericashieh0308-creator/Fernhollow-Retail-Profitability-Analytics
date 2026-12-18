# Fernhollow — Retail Profitability & Customer Intelligence

**New York University · Advanced Business Analytics · Team case study**

[Four-page executive brief](reports/Executive_Brief.pdf) · [Ya-Cheng Hsieh (Erica) | Individual work](CONTRIBUTIONS.md) · [Financial model guide](financial_model/README.md)

## Executive decision

**Target size reminders to the 300,000 holiday items most likely to come back for size reasons.** Across 1,000 paired Monte Carlo trials, the team projected **$334,365 in incremental net contribution** and a decline in returns from **28.68% to 27.69%**. These are academic estimates for a one-million-item plan. No commercial rollout or realized savings are claimed.

The holiday decision was whether extra orders would pay for discounts, refunds and fulfillment. A blanket 10% discount generated the largest modeled increase in retained revenue, **$4.12 million**, yet cost **$1.12 million** in contribution. Under the CFO stress assumptions the loss widened to **$1.58 million**.

| Policy | Mean retained revenue | Mean net contribution | Change vs. no action | Returns / shipped | Trials below baseline contribution |
|---|---:|---:|---:|---:|---:|
| No action | $38.31M | $10.01M | — | 28.68% | — |
| Blanket 10% off | $42.44M | $8.89M | −$1,115,039 | 29.49% | 100% |
| **Size reminder** | **$38.74M** | **$10.34M** | **+$334,365** | **27.69%** | **0%** |
| CFO stress · blanket | $39.40M | $8.43M | −$1,577,931 | 29.13% | 100% |
| CFO stress · reminder | $38.74M | $10.34M | +$334,365 | 27.69% | 0% |

Source: corrected Excel Results and Trials sheets. Changes use unrounded means. The CFO case minimizes promotional lift and increases assumed customer loss under final sale. Neither mechanism applies to reminders. [Compare stress outcomes](visualizations/stress.png).

## Customer intelligence

The team used **150,000 historical item records** and scored **500,000 holiday items**. Erica aggregated customer histories and used RapidMiner K-means to group **253,844 customers** by orders, prior returns, spending, discount exposure and tenure. Her mapping connected shopper behavior to the team's item-level forecasts.

| Segment | Customers | Scored items | Expected return rate | Proposed January action |
|---|---:|---:|---:|---|
| 0 · Lower risk | 139,096 | 246,386 | 23.54% | Test a 10% code to stimulate repeat purchases |
| 1 · Loyal | 50,592 | 139,260 | 27.97% | Test a $50 free-shipping threshold, down from $75 |
| 2 · High return | 64,156 | 114,354 | 40.60% | Keep standard terms to limit exposure |

![Share of scored items and expected returns by segment](visualizations/shares.png)

Segment 2 accounts for **22.9% of items and 32.4% of expected returns**. This concentration supports restraint on promotions. Target reminders separately by size risk across all three segments. The selected items have a 48.98% expected overall return rate.

## How to test the decision

1. Randomly assign 10% of eligible customers to a holdout group (customer-level assignment). Track cancellations, size returns and contribution per eligible item weekly. Pause expansion if projected returns exceed **28.18%** or incremental contribution turns negative.
2. Review mature returns after January 31. The reminder cleared the ceiling in 976 of 1,000 trials. Fixed customer mix and fitted probabilities leave forecast risk outside the simulation.
3. Randomize January offers within segment. Expand only when incremental contribution covers discounts or freight. Have merchandising wash-test the four products flagged by the team's review analysis.

## Methods and reproducibility

The team combined SAS checkout-time return scoring, chronological validation, RapidMiner segmentation, review analysis and Excel scenario modeling. Ten risk deciles crossed with three segments produced 30 groups. Splitting by reminder eligibility yielded 47 occupied cells. The plan doubles the scored volume. [Method and sources](methodology/README.md) explain the units and evidence.

| Resource | Purpose |
|---|---|
| [Financial framework](financial_model/README.md) | Refund accounting, policy assumptions and downside tests |
| [Chart gallery](visualizations/README.md) | Seven PNG and SVG exhibits |
| [Data availability](data/README.md) | Missing inputs and replication boundaries |
| [Calculations](analysis/results.py) · [Report generator](analysis/render.py) · [Tests](tests/test_results.py) | Audit saved trials and rebuild the portfolio |
| [Release checklist](PUBLIC_RELEASE_CHECKLIST.md) | Permissions and privacy review for existing public files |

From the repository root with Python 3 and [these packages](requirements.txt) installed, run the following commands.

```bash
python -m unittest discover -s tests -v
python -m analysis.render
```

The scripts read cached Excel outputs. They do not fit the models or generate new random draws. Original course data and analytical processes are unavailable here.

**Public release and privacy.** The team report is a sanitized public copy: account identifiers, internal server paths, and row-level customer, order and document identifiers are masked in selected screenshots. Analytical results, methods, and team attribution are unchanged. The original unredacted file was previously published; replacing it does not erase Git history. See the [release checklist](PUBLIC_RELEASE_CHECKLIST.md).

**Academic and AI disclosure.** This NYU team project used Codex for coding, analysis support and drafting, and Claude for review, as documented in the report appendix. AI assisted with portfolio writing, graphics and automated checks. Model development, text analysis and simulation were separate team workstreams.

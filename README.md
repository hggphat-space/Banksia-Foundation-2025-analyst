# Award Entry Funnel Analytics

**Analysing portal progression, withdrawal risk, and follow-up priorities for a national sustainability awards program.**

An end-to-end analytics project that takes a raw award-entry portal export through cleaning, feature engineering, exploratory analysis and dashboarding to answer a single operational question: where are applicants lost, and which of them are worth recovering?

> I took on this project because I wanted to practice on real, messy operational data instead of a tidy practice set. I started with a simple question, why do people begin an award entry and then walk away, and the answer that stuck with me was that most who drop out never come back after the first visit. That one finding changed how I think the team should follow up, and it is the kind of insight I want to be able to find in any business. (Logan)

`SQL` · `Python (pandas)` · `Power BI` · `Git`

---

## Business question
How can the awards program improve entry conversion by identifying portal drop-off patterns, category-level conversion gaps, and high-intent applicants requiring follow-up?

## Headline results
| Metric | Value |
|---|---|
| Portal records analysed | 164 |
| Submission conversion rate | 70.1% |
| Withdrawal rate | 29.3% |
| Applicants who never selected a category | 15 (all withdrew) |
| Recoverable high-intent lost leads | 7 |

## Key findings
- **Headline conversion is 70.1%, but real conversion is ~76%.** 13 of 48 "withdrawals" were blank/accidental starts (no category, <5% progress). Excluding them, conversion on genuine started entries is 76.2%. The main issue is funnel measurement: the portal can't tell a real start from an accidental one.
- **A third of genuine losses are recoverable.** 17 of 48 withdrawals were for winnable reasons (funding, timing, next-year), and 7 high-intent leads withdrew at 50%+ progress.
- **Withdrawal is a first-session event.** 75% of withdrawers never returned after day one, so follow-up must be immediate.
- **Category rates vary but samples are small.** Conversion spans 100% to 50%, though 7 of 15 categories have n<10 and are indicative only; the clearer signal is *where* each category loses people.
- **Behaviour is deadline-driven and improving.** 73% of entries started in the final two months, and conversion climbed from 29% (Aug) to 85% (Dec).

## Dashboard
![Dashboard](dashboard/dashboard_overview.png)

## What this project demonstrates
Business problem framing · data cleaning and validation · feature engineering · funnel and conversion analysis · category performance analysis · drop-off and withdrawal analysis · time-trend analysis · transparent lead scoring and segmentation · KPI design · Power BI dashboarding with DAX · SQL querying · business recommendations · ethical handling of anonymised data.

## How the project is built
```
data/raw/          Source export (anonymised, no PII)
data/processed/    Cleaned, analysis-ready and dashboard datasets
python/            01 cleaning + feature engineering, 02 analysis + exports, 03 deep-dive
sql/               Analytical queries (CTEs, window functions, CASE)
dashboard/         Power BI file and screenshots
docs/              Full case study
```

Reproduce:
```bash
pip install -r requirements.txt
cd python
python 01_clean_and_engineer.py
python 02_analysis_and_exports.py
python 03_deep_dive.py
```

## Read the full analysis
- [docs/ANALYSIS_REPORT.md](docs/ANALYSIS_REPORT.md) — formal analysis report (executive summary, methodology, findings, validation, recommendations)
- [docs/CASE_STUDY.md](docs/CASE_STUDY.md) — narrative case study (the question-by-question story)

## Data and privacy
The dataset is a single awards cycle (164 records). All names, organisation names, emails, phone numbers, internal notes and original IDs were removed before analysis; only anonymised operational fields are used. Findings are directional given the sample size.

---
*Logan Hoang — Data & Business Analyst*

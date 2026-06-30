# Award Entry Funnel Analysis Report

**Prepared by:** Logan Hoang
**Subject:** Entry conversion, drop-off, and lead-recovery analysis for a national sustainability awards program
**Dataset:** Anonymised entry-portal export, single awards cycle (Aug to Dec 2024), 164 records

---

## Executive summary

The awards program converts a healthy 70.1% of started entries into submissions, but loses 29.3% to withdrawal. The analysis shows these losses are concentrated, early, and partly recoverable rather than random.

Three findings drive the recommendations. First, a large share of recorded "losses" are blank or accidental starts rather than real abandonment: 13 of the 48 withdrawals never picked a category and made under 5% progress, meaning they likely never genuinely began. Excluding these, conversion among real started entries is 76.2% rather than 70.1%. This is primarily a funnel-measurement signal: the portal cannot currently distinguish a serious start from an accidental one. Second, withdrawal is overwhelmingly a first-session event, 75% of withdrawers never returned after day one, so any follow-up must be immediate. Third, roughly a third of genuine withdrawals (17 of 48) were for recoverable reasons such as funding, timing, or stated next-year intent, including seven high-intent applicants who withdrew at 50%+ completion.

A note on opportunity sizing: applicants who chose a category converted at 77.2%, but the no-category group showed near-zero intent, so they would not convert at that rate if nudged. A realistic recovery of 20 to 50% of them implies a conversion uplift of roughly 2 to 5 points, not the naive 7-point ceiling. The honest headline is a measurement and early-intent problem, not a guaranteed conversion win.

The recommended priorities are a guided category-selection step, an immediate first-session follow-up workflow, and a ranked recovery list focused on high-intent and recoverable applicants.

---

## Methodology

The analysis began from the raw anonymised portal export and followed a reproducible pipeline: profiling, cleaning and validation, feature engineering, descriptive analysis, and deep-dive analysis. All steps are scripted in Python (pandas) across three files (`01_clean_and_engineer.py`, `02_analysis_and_exports.py`, `03_deep_dive.py`); the core metrics are also expressed in SQL (`sql/sql_queries.sql`).

Engineered fields include days active, progress-stage bands, a category-selected flag, a high-intent-lost-lead flag (withdrawn at ≥50% progress), a transparent rule-based lead score, and a six-way applicant segment. A rule-based scoring model was chosen over machine learning because the sample (164 records) is too small for a model to generalise; an explainable points system is more appropriate and more useful to a non-technical team.

---

## Key metrics

| Metric | Value |
|---|---|
| Total entries | 164 |
| Submitted | 115 |
| Withdrawn | 48 |
| Open / partial | 1 |
| Submission conversion rate (all records) | 70.1% |
| Submission conversion rate (real starts, excl. blank starts) | 76.2% |
| Withdrawal rate | 29.3% |
| Accidental / blank starts (no category, <5% progress) | 13 |
| Recoverable withdrawals | 17 of 48 (35%) |
| High-intent lost leads (≥50% progress) | 7 |
| Withdrawers who never returned after day one | 36 of 48 (75%) |
| Average progress | 77.1% |

---

## Detailed findings

**1. Losses are front-loaded.** Of 48 withdrawals, the largest group never meaningfully started, and 75% had zero active days. The decisive moment is the first session.

**2. The no-category group is a measurement signal, not a clean opportunity.** All 15 no-category applicants withdrew at ~3% average progress; 13 made under 5% progress. These are most likely accidental or abandoned-at-entry starts rather than serious applicants the program lost. The actionable takeaway is that the portal should capture intent earlier and separate genuine starts from blank ones, after which the true conversion baseline (76.2% on real starts) can be measured properly. Treating this as a guaranteed conversion win would overstate it.

**3. Category risk and drop-off point both vary, but small samples warrant caution.** Conversion ranged from 100% (Agriculture, n=8) to 50% (Healthy Planet, Healthy People, n=10). Note that 7 of 15 categories have fewer than 10 records, so their rates are indicative only, not stable benchmarks (Agriculture's 100% is 8 of 8). The clearer pattern is the *drop-off point*: Circular Economy withdrawals exit early (~15% progress) while Biodiversity and Tourism exit mid-form (42 to 46%), suggesting onboarding fixes for some and form support for others.

**4. A third of losses are recoverable.** 17 of 48 withdrawals cited funding, timing, or next-year intent. Seven high-intent applicants withdrew at 50%+ progress (one fully complete), having collectively invested 506% of progress.

**5. Behaviour is deadline-driven and improving.** 73% of entries started in the final two months, and monthly conversion rose from 29% (Aug) to 85% (Dec), suggesting early starters need nurturing while the deadline cohort self-completes.

---

## Data quality and validation

The following checks were run and passed: raw and cleaned row counts match (164), no duplicate application IDs, all progress values within 0 to 100, no null outcomes, and outcome subtotals reconcile to the total (115 + 48 + 1 = 164). One record had a missing extension flag (defaulted to "No") and the "called as part of downloads" field was largely empty and excluded from analysis.

---

## Recommendations

1. **Capture intent and category earlier in the funnel** so genuine starts are separated from accidental ones. This improves measurement and may recover a modest share of borderline starters (estimated 2 to 5 conversion points, not a guaranteed 7).
2. **Trigger first-session follow-up**, since 75% of withdrawers never return after day one.
3. **Work a ranked recovery list** led by the 7 high-intent and 17 recoverable applicants.
4. **Tailor category support** by drop-off point: onboarding for early-exit categories, form support for mid-form exits.
5. **Concentrate reminders in the final 4 to 6 weeks** and nurture early, stalled entries rather than assuming completion.

---

## Limitations

Findings are based on a single awards cycle of 164 records and are directional, not statistically conclusive. The 100% withdrawal rate for no-category entries partly reflects how the portal records incomplete starts. Lead-scoring weights are judgement-based and should be tuned against actual recovery outcomes across future cycles.

---

## Privacy
Source: `banksia_entry_portal_anonymised_public.csv`. All personal and organisational identifiers were removed before analysis; only anonymised operational fields are used.

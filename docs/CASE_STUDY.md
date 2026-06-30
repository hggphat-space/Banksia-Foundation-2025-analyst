# Award Entry Funnel Analytics
### How a national sustainability awards program can convert more entries and recover the applicants it loses

*A Data Analyst case study by Logan Hoang*

---

## The setting

Every year a national sustainability awards program invites businesses and organisations to enter across categories like Circular Economy, Biodiversity and Social Impact. Each entrant opens an online entry, fills it in over days or weeks, and then either submits it or drifts away. **Who** this affects is the program team, who depend on completed entries, and the sustainable businesses who miss out on recognition. **What** I worked with is an anonymised export of that entry portal: 164 applications from a single awards cycle. **When** they came in was August to December 2024, and **where** the whole journey happens is the online entry portal.

The numbers looked healthy on the surface: 70.1% of started entries were submitted. But nearly 30% were withdrawn, and a withdrawn entry is a sustainable business that raised its hand and then walked away. That gap is the story.

---

## Why this analysis, and what it gives

It would be easy to report "70% converted" and stop. The reason I went further is that an averaged headline hides the decisions a team can actually act on. A program manager does not need to be told the conversion rate; they need to know **where** people are lost, **which** entries are worth chasing, and **what** single change would move the number most.

So the project was built to answer one question that turns data into action:

> **How can the program improve entry conversion by identifying where applicants drop off, which categories carry the highest withdrawal risk, and which applicants should be prioritised for follow-up?**

What this gives the organisation is not a description of the past but a prioritised to-do list: a friction point to fix, a follow-up list to work, and a calendar of when to act.

---

## Question 1: Where exactly are we losing people?

**Why ask it:** "29% withdrew" is a symptom. To treat it you need to know whether people quit at the start, the middle, or near the end, because each implies a different fix.

**What it gave:** the losses are front-loaded. Of the 48 withdrawals, the largest group never meaningfully started, and 75% of all withdrawers opened their entry and never came back, with a median of zero active days. The intervention window is therefore the very first session, not a polite reminder a week later.

The sharpest finding sits right at the entrance. **Every single one of the 15 applicants who never selected an award category went on to withdraw**, at an average of just 3% progress. That is 31% of all losses, lost at step one, before the real work even begins.

---

## Question 2: What is that first-step friction actually costing us?

**Why ask it:** finding a problem is junior work. Sizing it is what lets a manager decide whether it is worth fixing.

**What it gave:** applicants who did choose a category converted at 77.2%, compared with 70.1% overall. In other words, **removing the no-category drop-off alone is worth roughly a 7-point lift in conversion**. That single, quantified sentence reframes category selection from a minor UX detail into the highest-value fix available, and it costs almost nothing to implement.

---

## Question 3: Which categories carry the most risk, and why?

**Why ask it:** a program-wide average tells you nothing about where to send limited support. Categories behave differently, and the team's time is finite.

**What it gave:** conversion ranged from 100% (Agriculture and Primary Industries) down to 50% (Healthy Planet, Healthy People) and 56% (Marketing and Communications). More revealing than the rate is *where* each category loses people. No-category entrants quit at 3% progress, Circular Economy withdrawals quit early at 15%, but Biodiversity and Tourism withdrawals quit mid-form at 42 to 46%. **Different drop-off points call for different fixes:** onboarding and category guidance for the early quitters, form simplification or support for the mid-form quitters.

---

## Question 4: Who should we follow up first, and is it even worth it?

**Why ask it:** not every lost applicant is recoverable, and chasing all 48 equally wastes effort. The team needs a ranked list with a reason attached.

**What it gave:** a third of the losses are genuinely winnable. **17 of the 48 withdrawals (35%) were for recoverable reasons** like funding, timing, or explicit next-year intent, not lost interest. Within that, **seven "high-intent lost leads" had withdrawn at 50% or more progress** (one was fully complete), having invested a combined 506% of progress between them. These are not cold leads; they are warm ones the program already nearly won. I scored and segmented every applicant so the team gets a prioritised follow-up list rather than a guess.

---

## Question 5: When should we act?

**Why ask it:** the right action at the wrong time still fails. Timing the effort matters as much as the effort itself.

**What it gave:** behaviour is strongly deadline-driven. 73% of all entries started in the final two months, and conversion itself climbed steadily across the campaign, from 29% in August to 85% in December. Early starters were far more likely to drift; the deadline rush actually completed. **How** the team should use this: weight reminders and live support into the final four to six weeks, and treat early, stalled entries as a nurture group rather than assuming they will finish on their own.

---

## What I recommend

1. **Make category selection guided and early.** This directly targets the 15 first-step losses and is the single highest-return, lowest-cost fix, worth an estimated 7 conversion points.
2. **Work the recoverable list now.** Prioritise the 7 high-intent lost leads, leading with the funding and timing cases where a payment plan or extension could recover a near-complete entry.
3. **Tailor support by category.** Onboarding help for early-quit categories; worked examples and form support for mid-form quitters like Biodiversity and Healthy Planet.
4. **Front-load follow-up to the first session,** since 75% of withdrawers never return after day one.
5. **Build a next-year nurture list** from the genuine future-intent applicants so warm interest is not lost between cycles.

---

## How it was built (the 5W1H of the method)

Starting from the raw anonymised portal export, the pipeline cleans and validates the data, engineers the analytical fields (days active, progress stage, category-selected flag, high-intent flag, lead score and segment), runs the descriptive and deep-dive analysis, and feeds a Power BI dashboard. SQL queries reproduce the core metrics for a database setting. Tools: Python (pandas), SQL, Power BI (DAX), Git. Everything runs from three documented scripts.

## What this project demonstrates
Business problem framing, opportunity sizing, funnel and conversion analysis, category risk analysis, drop-off diagnosis, segmentation and transparent lead scoring, time-trend analysis, KPI and dashboard design, SQL, Python, business storytelling, and ethical handling of anonymised data.

## Honest limitations
This is one awards cycle of 164 records, so the findings are directional rather than statistically conclusive, and the 100% withdrawal rate for no-category entries partly reflects how the portal records incomplete starts. The lead-scoring weights are judgement-based and would be tuned against real recovery outcomes across future cycles. Stated plainly because knowing the limits of the data is part of the analysis.

---

## Data and privacy
The source is `banksia_entry_portal_anonymised_public.csv`. All names, organisation names, emails, phone numbers, internal notes and original IDs were removed and replaced with anonymous IDs before any analysis. Only anonymised operational fields are used, and no personal data appears anywhere in this project.

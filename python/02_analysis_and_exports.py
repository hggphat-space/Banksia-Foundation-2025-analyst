"""
STEP 2 of 2 - Analysis & Power BI Exports
Banksia Award Entry Portal | Author: Logan Hoang

Loads the cleaned file from step 1, runs the exploratory analysis,
prints the key insights, and exports summary tables for Power BI.

Input :  data/processed/entries_clean.csv
Output:  data/processed/summary_*.csv  +  entries_for_powerbi.csv
"""

import pandas as pd

df = pd.read_csv("../data/processed/entries_clean.csv")
total = len(df)

# ------------------------------------------------------------------
# 0. VALIDATION (sanity-check before any analysis is trusted)
# ------------------------------------------------------------------
print("=== VALIDATION ===")
print(f"Rows: {total} | Duplicate IDs: {df.Application_ID.duplicated().sum()} | "
      f"Progress 0-100: {df.Progress_Pct.between(0,100).all()} | "
      f"Outcome nulls: {df.Outcome.isna().sum()}")
assert df.Outcome.value_counts().sum() == total, "outcome parts do not sum to total"
print("All checks passed.\n")

# ------------------------------------------------------------------
# 1. HEADLINE KPIs
# ------------------------------------------------------------------
sub = (df.Outcome == "Submitted").sum()
wd = (df.Outcome == "Withdrawn").sum()
print("=== HEADLINE KPIs ===")
print(f"Total {total} | Submitted {sub} ({sub/total:.1%}) | Withdrawn {wd} ({wd/total:.1%})")
print(f"Avg progress {df.Progress_Pct.mean():.1f}% | Median {df.Progress_Pct.median():.0f}%")
print(f"Avg days active {df.Days_Active.mean():.1f} | Median {df.Days_Active.median():.0f}")

# ------------------------------------------------------------------
# 2. CONVERSION BY CATEGORY
# ------------------------------------------------------------------
cat = (df.groupby("Award_Category")
         .agg(Records=("Application_ID", "count"),
              Submitted=("Outcome", lambda s: (s == "Submitted").sum()),
              Avg_Progress=("Progress_Pct", "mean"))
         .reset_index())
cat["Conversion_Rate"] = (cat.Submitted / cat.Records).round(3)
cat = cat.sort_values("Conversion_Rate", ascending=False)
print("\n=== CONVERSION BY CATEGORY ===")
print(cat.to_string(index=False))

# ------------------------------------------------------------------
# 3. WITHDRAWAL DROP-OFF BY STAGE
# ------------------------------------------------------------------
print("\n=== WITHDRAWN BY PROGRESS STAGE ===")
print(df[df.Outcome == "Withdrawn"].Progress_Stage.value_counts())

# ------------------------------------------------------------------
# 4. HIGH-INTENT LOST LEADS
# ------------------------------------------------------------------
hill = df[df.High_Intent_Lost_Lead == "Yes"]
print(f"\n=== HIGH-INTENT LOST LEADS: {len(hill)} ===")
print(hill[["Application_ID", "Award_Category", "Progress_Pct", "Issue_Type"]].to_string(index=False))

# ------------------------------------------------------------------
# 5. CATEGORY SELECTION AS EARLY DROP-OFF SIGNAL
# ------------------------------------------------------------------
print("\n=== CATEGORY SELECTED vs WITHDRAWAL ===")
print(df.groupby("Category_Selected").Outcome.value_counts())

# ------------------------------------------------------------------
# 6. MONTHLY TREND
# ------------------------------------------------------------------
print("\n=== ENTRIES BY MONTH ===")
print(df.Created_Month.value_counts().sort_index())

# ------------------------------------------------------------------
# 7. SEGMENTS
# ------------------------------------------------------------------
print("\n=== LEAD SEGMENTS ===")
print(df.Segment.value_counts())

# ------------------------------------------------------------------
# 8. EXPORTS FOR POWER BI
# ------------------------------------------------------------------
cat.to_csv("../data/processed/summary_category_conversion.csv", index=False)
df.Segment.value_counts().rename_axis("Segment").reset_index(name="Count") \
  .to_csv("../data/processed/summary_segments.csv", index=False)
df.to_csv("../data/processed/entries_for_powerbi.csv", index=False)

# headline KPI summary table (used in the analysis report)
sub = (df.Outcome == "Submitted").sum()
wd = (df.Outcome == "Withdrawn").sum()
pd.DataFrame({
    "Metric": ["Total entries", "Submitted", "Withdrawn", "Conversion rate",
               "Withdrawal rate", "Conversion if category chosen",
               "High-intent lost leads", "Avg progress"],
    "Value": [total, sub, wd, f"{sub/total:.1%}", f"{wd/total:.1%}",
              f"{(df[df.Category_Selected=='Yes'].Outcome=='Submitted').mean():.1%}",
              (df.High_Intent_Lost_Lead == "Yes").sum(), f"{df.Progress_Pct.mean():.1f}%"]
}).to_csv("../data/processed/summary_kpis.csv", index=False)

print("\n[save] exported summary_category_conversion.csv, summary_segments.csv, "
      "summary_kpis.csv, entries_for_powerbi.csv")

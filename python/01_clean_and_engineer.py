"""
STEP 1 of 2 - Clean & Feature Engineer
Banksia Award Entry Portal | Author: Logan Hoang

Starts from the RAW anonymised export and produces an analysis-ready file.
Workflow demonstrated: load raw -> profile -> clean -> validate -> engineer features -> save.
Privacy: anonymised IDs only. No names, emails, phones, or org names are used.

Input :  data/raw/entries_raw.csv
Output:  data/processed/entries_clean.csv
"""

import pandas as pd
import numpy as np

RAW = "../data/raw/entries_raw.csv"
OUT = "../data/processed/entries_clean.csv"

# ------------------------------------------------------------------
# 1. LOAD RAW
# ------------------------------------------------------------------
df = pd.read_csv(RAW)
print(f"[load] raw shape: {df.shape}")

# ------------------------------------------------------------------
# 2. PROFILE (understand before changing)
# ------------------------------------------------------------------
print("\n[profile] columns:", list(df.columns))
print("\n[profile] missing values per column:")
print(df.isna().sum()[df.isna().sum() > 0] if df.isna().sum().any() else "  none")

# ------------------------------------------------------------------
# 3. CLEAN
# ------------------------------------------------------------------
# 3a. drop exact duplicate rows
before = len(df)
df = df.drop_duplicates()
print(f"\n[clean] removed {before - len(df)} duplicate rows")

# 3b. standardise the key outcome column name
df = df.rename(columns={"Outcome_Label": "Outcome"})

# 3c. fix obvious blanks
df["Extension_Flag"] = df["Extension_Flag"].fillna("No")
df["Issue_Type"] = df["Issue_Type"].fillna("No Notes")

# 3d. force progress into a valid 0-100 integer
df["Progress_Pct"] = pd.to_numeric(df["Progress_Pct"], errors="coerce").fillna(0).clip(0, 100).astype(int)

# 3e. parse dates
df["Form_Created"] = pd.to_datetime(df["Form_Created"], errors="coerce")
df["Updated"] = pd.to_datetime(df["Updated"], errors="coerce")

# ------------------------------------------------------------------
# 4. FEATURE ENGINEERING (the new analytical fields)
# ------------------------------------------------------------------
# 4a. how long the applicant was active
df["Days_Active"] = (df["Updated"] - df["Form_Created"]).dt.days.clip(lower=0)

# 4b. month the entry started (for trend analysis)
df["Created_Month"] = df["Form_Created"].dt.to_period("M").astype(str)

# 4c. did they pick a category at all? (early-intent signal)
df["Category_Selected"] = np.where(
    df["Award_Category"].str.strip().str.lower() == "no category selected", "No", "Yes")

# 4d. progress band
def progress_stage(p):
    if p == 0:       return "0% Not Started"
    if p < 25:       return "1-24% Early"
    if p < 50:       return "25-49% Mid"
    if p < 75:       return "50-74% Advanced"
    if p < 100:      return "75-99% Near Complete"
    return "100% Complete"
df["Progress_Stage"] = df["Progress_Pct"].apply(progress_stage)

# 4e. funnel stage
df["Funnel_Stage"] = np.select(
    [df["Outcome"] == "Submitted", df["Outcome"] == "Withdrawn"],
    ["Converted", "Withdrawn"], default="In Progress")

# 4f. high-intent lost lead = withdrew at 50%+ progress
df["High_Intent_Lost_Lead"] = np.where(
    (df["Outcome"] == "Withdrawn") & (df["Progress_Pct"] >= 50), "Yes", "No")

# 4g. transparent rule-based lead score (no black box, explainable)
def lead_score(r):
    s = r["Progress_Pct"] * 0.4                              # effort invested
    s += 20 if r["Category_Selected"] == "Yes" else 0       # clear intent
    s += 10 if r["Days_Active"] >= 7 else 0                 # sustained engagement
    if r["Issue_Type"] in ("Funding / Payment", "Timing / Capacity"):
        s += 15                                             # recoverable blocker
    if r["Issue_Type"] == "Next Year Opportunity":
        s += 5
    return round(s, 1)
df["Lead_Score"] = df.apply(lead_score, axis=1)

# 4h. actionable segment
def segment(r):
    if r["Outcome"] == "Submitted":                         return "Converted"
    if r["High_Intent_Lost_Lead"] == "Yes":                 return "High-Intent Lost Lead"
    if r["Issue_Type"] == "Next Year Opportunity":          return "Next-Year Opportunity"
    if r["Category_Selected"] == "No":                      return "Category Guidance Needed"
    if r["Progress_Pct"] >= 25:                             return "Mid-Progress Nurture"
    return "Early-Stage Low Intent"
df["Segment"] = df.apply(segment, axis=1)

# ------------------------------------------------------------------
# 5. VALIDATE (catch errors before saving)
# ------------------------------------------------------------------
total = len(df)
assert df["Progress_Pct"].between(0, 100).all(), "progress out of range!"
assert df["Outcome"].notna().all(), "missing outcome!"
print(f"\n[validate] {total} rows | outcomes: {df['Outcome'].value_counts().to_dict()}")
print("[validate] checks passed")

# ------------------------------------------------------------------
# 6. SAVE ANALYSIS-READY FILE
# ------------------------------------------------------------------
keep = ["Application_ID", "Form_Created", "Created_Month", "Updated", "Days_Active",
        "Award_Category", "Category_Selected", "Progress_Pct", "Progress_Stage",
        "Form_Status", "Withdrawn_Flag", "Extension_Flag", "Outcome", "Funnel_Stage",
        "Issue_Type", "High_Intent_Lost_Lead", "Lead_Score", "Segment"]
df[keep].to_csv(OUT, index=False)
print(f"\n[save] wrote {OUT}")

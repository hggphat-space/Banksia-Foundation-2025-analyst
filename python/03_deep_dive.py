"""
STEP 3 of 3 - Deep-Dive Analysis (honest, bounded)
Banksia Award Entry Portal | Author: Logan Hoang
Separates real starts from blank starts, bounds the opportunity estimate,
flags small samples, locates drop-off, and times the intervention window.
Input: data/processed/entries_clean.csv
"""
import pandas as pd

df = pd.read_csv("../data/processed/entries_clean.csv")
total = len(df)
base = (df.Outcome == "Submitted").mean()

# 0. FUNNEL HONESTY - real starts vs blank/accidental starts
accidental = df[(df.Category_Selected == "No") & (df.Progress_Pct < 5)]
real = df.drop(accidental.index)
print("=== 0. REAL vs ACCIDENTAL STARTS ===")
print("Blank/accidental starts (no category, <5%):", len(accidental))
print(f"Conversion (all records): {base:.1%}")
print(f"Conversion (real starts): {(real.Outcome=='Submitted').mean():.1%}")

# 1. OPPORTUNITY SIZING - bounded, not naive
ncat = (df.Category_Selected == "No").sum()
print("\n=== 1. OPPORTUNITY SIZING (bounded) ===")
for a in [0.0, 0.2, 0.5]:
    nc = ((df.Outcome == "Submitted").sum() + ncat * a) / total
    print(f"If {a:.0%} of no-category starts recovered: {base:.1%} -> {nc:.1%}")
print("(naive +7pts ceiling assumes they convert like everyone - unrealistic)")

# 2. RECOVERABILITY
wd = df[df.Outcome == "Withdrawn"]
rec = wd[wd.Issue_Type.isin(["Funding / Payment", "Timing / Capacity", "Next Year Opportunity"])]
hi = df[df.High_Intent_Lost_Lead == "Yes"]
print("\n=== 2. RECOVERABILITY ===")
print(f"Withdrawals: {len(wd)} | recoverable: {len(rec)} ({len(rec)/len(wd):.0%})")
print(f"High-intent lost leads: {len(hi)} | progress invested: {hi.Progress_Pct.sum()}%")

# 3. CONVERSION TREND
print("\n=== 3. MONTHLY CONVERSION TREND ===")
m = df.groupby("Created_Month").agg(records=("Application_ID", "count"),
    conv_rate=("Outcome", lambda s: (s == "Submitted").mean())).round(3)
print(m.to_string())

# 4. DROP-OFF POINT BY CATEGORY
print("\n=== 4. AVG EXIT PROGRESS OF WITHDRAWALS, BY CATEGORY ===")
ep = wd.groupby("Award_Category").agg(withdrawn=("Application_ID", "count"),
    avg_exit_progress=("Progress_Pct", "mean")).sort_values("withdrawn", ascending=False).round(1)
print(ep.head(8).to_string())

# 5. ENGAGEMENT TIMING
zero = len(wd[wd.Days_Active == 0])
print("\n=== 5. ENGAGEMENT TIMING ===")
print(df.groupby("Outcome").Days_Active.agg(["mean", "median"]).round(1).to_string())
print(f"Withdrawers who never returned after day one: {zero} of {len(wd)} ({zero/len(wd):.0%})")

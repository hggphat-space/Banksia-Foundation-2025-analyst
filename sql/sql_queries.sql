-- ============================================================
-- Banksia Award Entry Portal — Analytical SQL
-- Author: Logan Hoang
-- Demonstrates: aggregation, CASE logic, CTEs, window functions
-- Tested on SQLite; standard SQL, runs on PostgreSQL with minor edits.
-- Table: entries (loaded from banksia_entry_portal_cleaned_analysis.csv)
-- ============================================================

-- 1. HEADLINE KPIs ------------------------------------------------
SELECT
    COUNT(*)                                                              AS total_records,
    SUM(CASE WHEN Outcome = 'Submitted' THEN 1 ELSE 0 END)               AS submitted,
    SUM(CASE WHEN Outcome = 'Withdrawn' THEN 1 ELSE 0 END)               AS withdrawn,
    ROUND(100.0 * SUM(CASE WHEN Outcome = 'Submitted' THEN 1 ELSE 0 END)
          / COUNT(*), 1)                                                 AS conversion_rate_pct,
    ROUND(AVG(Progress_Pct), 1)                                          AS avg_progress,
    ROUND(AVG(Days_Active), 1)                                           AS avg_days_active
FROM entries;

-- 2. CONVERSION BY CATEGORY, RANKED (CTE + window function) -------
WITH cat AS (
    SELECT
        Award_Category,
        COUNT(*)                                                         AS records,
        SUM(CASE WHEN Outcome = 'Submitted' THEN 1 ELSE 0 END)           AS submitted,
        ROUND(100.0 * SUM(CASE WHEN Outcome = 'Submitted' THEN 1 ELSE 0 END)
              / COUNT(*), 1)                                             AS conversion_rate
    FROM entries
    GROUP BY Award_Category
)
SELECT
    Award_Category, records, submitted, conversion_rate,
    RANK() OVER (ORDER BY conversion_rate DESC)                          AS conversion_rank
FROM cat
ORDER BY conversion_rank;

-- 3. WITHDRAWAL BY PROGRESS STAGE (where does drop-off happen) ----
SELECT Progress_Stage, COUNT(*) AS withdrawn
FROM entries
WHERE Outcome = 'Withdrawn'
GROUP BY Progress_Stage
ORDER BY withdrawn DESC;

-- 4. HIGH-INTENT LOST LEADS (recoverable) ------------------------
SELECT Application_ID, Award_Category, Progress_Pct, Issue_Type
FROM entries
WHERE Outcome = 'Withdrawn' AND Progress_Pct >= 50
ORDER BY Progress_Pct DESC;

-- 5. ISSUE TYPES BEHIND WITHDRAWALS ------------------------------
SELECT Issue_Type, COUNT(*) AS withdrawn
FROM entries
WHERE Outcome = 'Withdrawn'
GROUP BY Issue_Type
ORDER BY withdrawn DESC;

-- 6. APPLICANT SEGMENTATION (CASE logic) -------------------------
SELECT
    CASE
        WHEN Outcome = 'Submitted'                                  THEN 'Converted'
        WHEN Outcome = 'Withdrawn' AND Progress_Pct >= 50           THEN 'High-Intent Lost Lead'
        WHEN Outcome = 'Withdrawn' AND Issue_Type = 'Next Year Opportunity'
                                                                    THEN 'Next-Year Opportunity'
        WHEN Category_Selected = 'No'                               THEN 'Category Guidance Needed'
        WHEN Progress_Pct >= 25                                     THEN 'Mid-Progress Nurture'
        ELSE 'Early-Stage Low Intent'
    END AS segment,
    COUNT(*) AS applicants
FROM entries
GROUP BY segment
ORDER BY applicants DESC;

-- 7. MONTHLY TREND WITH RUNNING TOTAL (window function) ----------
SELECT
    Created_Month,
    COUNT(*)                                       AS entries,
    SUM(COUNT(*)) OVER (ORDER BY Created_Month)     AS running_total
FROM entries
GROUP BY Created_Month
ORDER BY Created_Month;

-- 8. CATEGORY SELECTION AS EARLY DROP-OFF SIGNAL -----------------
SELECT
    Category_Selected,
    COUNT(*)                                                          AS records,
    SUM(CASE WHEN Outcome = 'Withdrawn' THEN 1 ELSE 0 END)            AS withdrawn,
    ROUND(100.0 * SUM(CASE WHEN Outcome = 'Withdrawn' THEN 1 ELSE 0 END)
          / COUNT(*), 1)                                             AS withdrawal_rate
FROM entries
GROUP BY Category_Selected;

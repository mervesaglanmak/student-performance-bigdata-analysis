-- SQL QUERY 1: Impact of Parental Support on Student Performance
-- Groups students by parental involvement and calculates average scores

SELECT
    PARENT_SUPPORT,
    ROUND(AVG(SCORE), 2) AS AVG_SCORE,
    ROUND(AVG(STUDY_HOURS), 2) AS AVG_STUDY_HOURS,
    COUNT(*) AS TOTAL_STUDENTS
FROM PERFORMANCE_ANALYSIS_TABLE
GROUP BY PARENT_SUPPORT
ORDER BY AVG_SCORE DESC;

-- SQL QUERY 2: High Effort vs. Low Effort Analysis
-- Compares top 50% students (by study hours) vs bottom 50%

WITH EffortGroups AS (
    SELECT
        SCORE,
        CASE
            WHEN STUDY_HOURS >= (SELECT MEDIAN(STUDY_HOURS) FROM PERFORMANCE_ANALYSIS_TABLE) 
            THEN 'High Effort (Top 50%)'
            ELSE 'Low Effort (Bottom 50%)'
        END AS EFFORT_LEVEL
    FROM PERFORMANCE_ANALYSIS_TABLE
)
SELECT
    EFFORT_LEVEL,
    ROUND(AVG(SCORE), 2) AS AVERAGE_EXAM_SCORE
FROM EffortGroups
GROUP BY EFFORT_LEVEL
ORDER BY AVERAGE_EXAM_SCORE DESC;
-- Readmission performance by ownership type (groups with 5+ scored hospitals)
SELECT ownership, COUNT(*) AS hospitals, ROUND(AVG(weighted_err),4) AS avg_weighted_err,
       ROUND(100.0*COUNT(*) FILTER (WHERE measures_above_1 >= 1)/COUNT(*),1) AS pct_any_above_1
FROM hospital_scores WHERE weighted_err IS NOT NULL AND ownership IS NOT NULL
GROUP BY ownership HAVING COUNT(*) >= 5 ORDER BY avg_weighted_err DESC;

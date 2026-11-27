-- Which conditions drive excess readmissions across the three states
SELECT condition,
       COUNT(*) FILTER (WHERE err IS NOT NULL) AS hospitals_scored,
       COUNT(*) FILTER (WHERE err > 1) AS hospitals_above_1,
       ROUND(100.0*COUNT(*) FILTER (WHERE err > 1)/COUNT(*) FILTER (WHERE err IS NOT NULL),1) AS pct_above_1,
       ROUND(MEDIAN(err),4) AS median_err,
       ROUND(SUM(GREATEST(excess_readmissions,0)),0) AS est_excess_readmissions
FROM measures GROUP BY condition ORDER BY est_excess_readmissions DESC;

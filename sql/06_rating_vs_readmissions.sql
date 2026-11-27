-- Do lower-rated hospitals readmit more?
SELECT COALESCE(CAST(star_rating AS VARCHAR),'Not rated') AS star_rating,
       COUNT(*) AS hospitals,
       ROUND(AVG(weighted_err),4) AS avg_weighted_err,
       ROUND(100.0*COUNT(*) FILTER (WHERE measures_above_1 >= 3)/COUNT(*),1) AS pct_with_3plus_above_1
FROM hospital_scores WHERE weighted_err IS NOT NULL
GROUP BY 1 ORDER BY 1;

-- Priority tiers for an analytics partnership pitch
-- Tier 1: 3+ conditions above expected AND 10+ estimated excess readmissions
-- Tier 2: 2+ conditions above expected OR 10+ estimated excess readmissions
CREATE OR REPLACE TABLE targets AS
SELECT *,
  CASE WHEN measures_above_1 >= 3 AND est_excess_readmissions >= 10 THEN 'Tier 1'
       WHEN measures_above_1 >= 2 OR est_excess_readmissions >= 10 THEN 'Tier 2'
       ELSE 'Monitor' END AS tier,
  RANK() OVER (ORDER BY est_excess_readmissions DESC) AS excess_rank
FROM hospital_scores WHERE scored_measures > 0;
SELECT tier, COUNT(*) AS hospitals, ROUND(SUM(est_excess_readmissions),0) AS est_excess_readmissions,
       ROUND(100.0*SUM(est_excess_readmissions)/(SELECT SUM(est_excess_readmissions) FROM targets),1) AS pct_of_total
FROM targets GROUP BY tier ORDER BY tier;

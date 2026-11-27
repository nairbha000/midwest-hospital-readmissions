-- How each state performs on readmissions and star ratings
WITH m AS (
  SELECT state, COUNT(*) FILTER (WHERE err IS NOT NULL) AS scored_measures,
         COUNT(*) FILTER (WHERE err > 1) AS measures_above_1,
         SUM(discharges * err) FILTER (WHERE err IS NOT NULL AND discharges IS NOT NULL) / SUM(discharges) FILTER (WHERE err IS NOT NULL AND discharges IS NOT NULL) AS weighted_err,
         SUM(GREATEST(excess_readmissions,0)) AS excess_readmissions_above_expected
  FROM measures GROUP BY state),
hp AS (
  SELECT state, COUNT(DISTINCT facility_id) AS hrrp_hospitals,
         COUNT(DISTINCT facility_id) FILTER (WHERE err > 1) AS hospitals_with_any_measure_above_1
  FROM measures GROUP BY state),
r AS (
  SELECT state, COUNT(star_rating) AS rated_hospitals, ROUND(AVG(star_rating),2) AS avg_star_rating,
         COUNT(*) FILTER (WHERE star_rating <= 2) AS hospitals_1_or_2_stars
  FROM hospitals GROUP BY state)
SELECT hp.state, hp.hrrp_hospitals, hp.hospitals_with_any_measure_above_1,
       ROUND(100.0*hp.hospitals_with_any_measure_above_1/hp.hrrp_hospitals,1) AS pct_hospitals_any_above_1,
       m.scored_measures, m.measures_above_1, ROUND(100.0*m.measures_above_1/m.scored_measures,1) AS pct_measures_above_1,
       ROUND(m.weighted_err,4) AS discharge_weighted_err, ROUND(m.excess_readmissions_above_expected,0) AS est_excess_readmissions,
       r.rated_hospitals, r.avg_star_rating, r.hospitals_1_or_2_stars
FROM hp JOIN m USING (state) JOIN r USING (state) ORDER BY hp.state;

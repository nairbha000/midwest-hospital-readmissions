-- One row per hospital: how many conditions are above expected and by how much
CREATE OR REPLACE TABLE hospital_scores AS
SELECT m.facility_id, ANY_VALUE(m.facility_name) AS facility_name, ANY_VALUE(m.state) AS state,
       COUNT(*) FILTER (WHERE m.err IS NOT NULL) AS scored_measures,
       COUNT(*) FILTER (WHERE m.err > 1) AS measures_above_1,
       MAX(m.err) AS worst_err,
       ARG_MAX(m.condition, m.err) AS worst_condition,
       SUM(m.discharges) FILTER (WHERE m.err IS NOT NULL) AS scored_discharges,
       SUM(m.discharges*m.err) FILTER (WHERE m.err IS NOT NULL AND m.discharges IS NOT NULL) / SUM(m.discharges) FILTER (WHERE m.err IS NOT NULL AND m.discharges IS NOT NULL) AS weighted_err,
       SUM(GREATEST(m.excess_readmissions,0)) AS est_excess_readmissions,
       ANY_VALUE(h.city) AS city, ANY_VALUE(h.hospital_ownership) AS ownership, ANY_VALUE(h.star_rating) AS star_rating
FROM measures m LEFT JOIN hospitals h USING (facility_id)
GROUP BY m.facility_id;
SELECT * FROM hospital_scores ORDER BY est_excess_readmissions DESC NULLS LAST;

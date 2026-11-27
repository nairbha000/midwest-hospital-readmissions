-- Row counts, missing values and join coverage for the three states
SELECT 'general_info_hospitals' AS check_name, COUNT(*) AS value FROM gen_raw WHERE state IN ('MN','WI','IL')
UNION ALL SELECT 'hrrp_rows', COUNT(*) FROM hrrp_raw WHERE state IN ('MN','WI','IL')
UNION ALL SELECT 'hrrp_hospitals', COUNT(DISTINCT facility_id) FROM hrrp_raw WHERE state IN ('MN','WI','IL')
UNION ALL SELECT 'hrrp_rows_missing_ratio', COUNT(*) FILTER (WHERE TRY_CAST(excess_readmission_ratio AS DOUBLE) IS NULL) FROM hrrp_raw WHERE state IN ('MN','WI','IL')
UNION ALL SELECT 'hrrp_rows_missing_discharges', COUNT(*) FILTER (WHERE TRY_CAST(number_of_discharges AS INTEGER) IS NULL) FROM hrrp_raw WHERE state IN ('MN','WI','IL')
UNION ALL SELECT 'hrrp_hospitals_matched_to_general_info', COUNT(DISTINCT h.facility_id)
  FROM hrrp_raw h JOIN gen_raw g USING (facility_id) WHERE h.state IN ('MN','WI','IL');

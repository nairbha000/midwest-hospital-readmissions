-- Clean hospital and measure tables for MN, WI and IL
CREATE OR REPLACE TABLE hospitals AS
SELECT facility_id, facility_name, city_town AS city, state, hospital_type, hospital_ownership,
       TRY_CAST(hospital_overall_rating AS INTEGER) AS star_rating
FROM gen_raw WHERE state IN ('MN','WI','IL');

CREATE OR REPLACE TABLE measures AS
SELECT h.facility_id, h.facility_name, h.state,
       REPLACE(REPLACE(h.measure_name,'READM-30-',''),'-HRRP','') AS condition,
       TRY_CAST(h.number_of_discharges AS INTEGER) AS discharges,
       TRY_CAST(h.excess_readmission_ratio AS DOUBLE) AS err,
       TRY_CAST(h.predicted_readmission_rate AS DOUBLE) AS predicted_rate,
       TRY_CAST(h.expected_readmission_rate AS DOUBLE) AS expected_rate,
       -- Estimated readmissions above what CMS expects for a similar hospital
       TRY_CAST(h.number_of_discharges AS INTEGER)
         * (TRY_CAST(h.predicted_readmission_rate AS DOUBLE) - TRY_CAST(h.expected_readmission_rate AS DOUBLE)) / 100.0
         AS excess_readmissions
FROM hrrp_raw h WHERE h.state IN ('MN','WI','IL');

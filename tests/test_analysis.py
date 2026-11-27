"""Checks that the SQL outputs agree with each other and with CMS definitions."""
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import run_analysis as ra  # noqa: E402


@pytest.fixture(scope="module")
def con():
    c = ra.connect()
    for path in sorted(ra.SQL.glob("*.sql")):
        ra.run_file(c, path)
    return c


def one(con, sql):
    return con.execute(sql).fetchall()[0][0]


def test_every_hospital_has_six_measures(con):
    assert one(con, "SELECT COUNT(*) FROM (SELECT facility_id FROM measures GROUP BY 1 HAVING COUNT(*) <> 6)") == 0


def test_only_three_states(con):
    assert one(con, "SELECT COUNT(DISTINCT state) FROM measures") == 3


def test_ratio_matches_predicted_over_expected(con):
    # CMS defines the excess readmission ratio as predicted / expected
    bad = one(con, """SELECT COUNT(*) FROM measures WHERE err IS NOT NULL
                      AND ABS(err - predicted_rate / expected_rate) > 0.001""")
    assert bad == 0


def test_excess_totals_agree(con):
    by_state = one(con, "SELECT SUM(GREATEST(excess_readmissions,0)) FROM measures")
    by_hosp = one(con, "SELECT SUM(est_excess_readmissions) FROM hospital_scores")
    by_tier = one(con, "SELECT SUM(est_excess_readmissions) FROM targets")
    assert by_state == pytest.approx(by_hosp) == pytest.approx(by_tier)


def test_tiers_cover_all_scored_hospitals(con):
    scored = one(con, "SELECT COUNT(*) FROM hospital_scores WHERE scored_measures > 0")
    assert one(con, "SELECT COUNT(*) FROM targets") == scored


def test_tier1_rule(con):
    assert one(con, """SELECT COUNT(*) FROM targets WHERE tier = 'Tier 1'
                       AND (measures_above_1 < 3 OR est_excess_readmissions < 10)""") == 0


def test_weighted_ratio_within_measure_range(con):
    bad = one(con, """SELECT COUNT(*) FROM hospital_scores s WHERE weighted_err IS NOT NULL AND
        (weighted_err < (SELECT MIN(err) FROM measures m WHERE m.facility_id = s.facility_id) - 1e-9 OR
         weighted_err > (SELECT MAX(err) FROM measures m WHERE m.facility_id = s.facility_id) + 1e-9)""")
    assert bad == 0

# Midwest Hospital Readmissions: Where an Analytics Partner Would Help Most

[![tests](https://github.com/nairbha000/midwest-hospital-readmissions/actions/workflows/tests.yml/badge.svg)](https://github.com/nairbha000/midwest-hospital-readmissions/actions/workflows/tests.yml) ![Python](https://img.shields.io/badge/python-3.11-blue) ![License: MIT](https://img.shields.io/badge/license-MIT-green)

SQL analysis of Medicare readmission and quality data for every hospital in **Minnesota, Wisconsin and Illinois**, used to rank which hospitals would get the most value from a readmissions-focused analytics partnership.

**Data:** CMS Hospital General Information (472 hospitals in the three states) and the FY 2026 Hospital Readmissions Reduction Program file (225 hospitals, 6 conditions each, discharges from July 2021 to June 2024).

## Key findings

1. **Illinois is the outlier.** 58% of Illinois hospitals' scored measures readmit above CMS's expected rate, compared with 31% in Minnesota and 34% in Wisconsin. Illinois has about half the hospitals in the program but accounts for **81% of the estimated excess readmissions** (705 of 867).
2. **Two conditions drive most of the problem.** Heart failure (367) and pneumonia (309) make up **78%** of estimated excess readmissions across all three states.
3. **The problem is concentrated.** 21 hospitals (10% of the 216 with scored results) account for **49%** of estimated excess readmissions. Eighteen are in Illinois and three in Minnesota. None are in Wisconsin.
4. **Star ratings line up with readmissions, but not perfectly.** 1-star hospitals average an excess readmission ratio of 1.056, and 73% are above expected on 3+ conditions; 5-star hospitals average 0.975 and 22%. But 6 of the 21 Tier 1 targets still hold 4 or 5 stars (Silver Cross has 5), so screening on star ratings alone would miss them.

![State comparison](charts/state_comparison.png)
![Conditions](charts/conditions.png)
![Star rating vs readmissions](charts/rating_vs_readmissions.png)

## Partnership recommendation

**Lead with Tier 1 hospitals and a heart-failure and pneumonia offer.**

| Tier | Rule | Hospitals | Share of estimated excess readmissions |
|---|---|---|---|
| Tier 1 | 3+ conditions above expected **and** 10+ estimated excess readmissions | 21 | 49% |
| Tier 2 | 2+ conditions above expected **or** 10+ estimated excess readmissions | 95 | 47% |
| Monitor | Everything else | 100 | 5% |

Top Tier 1 hospitals by estimated excess readmissions:

| Hospital | City | State | Conditions above expected | Est. excess readmissions | Stars |
|---|---|---|---|---|---|
| Palos Community Hospital | Palos Heights | IL | 5 of 6 | 49 | 4 |
| Silver Cross Hospital and Medical Centers | New Lenox | IL | 3 of 6 | 41 | 5 |
| Carle Foundation Hospital | Urbana | IL | 5 of 6 | 39 | 2 |
| Elmhurst Memorial Hospital | Elmhurst | IL | 5 of 6 | 32 | 3 |
| Advocate Christ Hospital & Medical Center | Oak Lawn | IL | 5 of 6 | 25 | 3 |
| OSF Little Company of Mary Medical Center | Evergreen Park | IL | 4 of 4 | 23 | 2 |
| UW Health | Rockford | IL | 5 of 5 | 18 | 3 |
| Edward Hospital | Naperville | IL | 5 of 6 | 18 | 3 |
| Park Nicollet Methodist Hospital | St. Louis Park | MN | 6 of 6 | 17 | 3 |
| North Memorial Health Hospital | Robbinsdale | MN | 4 of 5 | 17 | 1 |

The full ranked list of all 216 hospitals is in `outputs/all_hospital_targets.csv`.

Why this pitch works:
- **Hospitals already have a financial reason to care.** Under the Hospital Readmissions Reduction Program, Medicare reduces payments to hospitals with excess readmissions.
- **A narrow offer is easier to sell.** Heart failure and pneumonia cover most of the gap, so a partnership focused on post-discharge follow-up for those two conditions targets the bulk of the opportunity.
- **The Chicago area is the place to start.** 12 of the 21 Tier 1 hospitals are in the Chicago metro area, so one regional team could cover more than half of them.

## Method

- **Excess readmission ratio (ERR):** CMS's predicted readmission rate divided by the expected rate for a similar hospital. Above 1.0 means more readmissions than expected.
- **Estimated excess readmissions:** discharges × (predicted rate − expected rate), summed only over conditions above expected. This is my estimate, not a CMS figure.
- **Discharge-weighted ERR:** each hospital's ratios weighted by discharge volume, so high-volume conditions count more.

## Limitations

- CMS suppresses small-volume results: 439 of 1,350 measure rows have no ratio and 727 have no discharge count. Estimated excess readmissions only count rows with both, so the totals are **understated**, especially for small hospitals.
- The readmission data covers discharges from July 2021 to June 2024 and won't reflect changes since then.
- The files don't link hospitals to their parent health systems, so the ranking is by hospital, not by system.
- 3 of the 225 program hospitals don't appear in the general information file, so they have no star rating or ownership.

## Repo layout

```
sql/                 8 SQL files: data quality, tables, state, condition, hospital scores, ratings, ownership, targets
run_analysis.py      loads the CSVs into DuckDB and runs every SQL file
make_charts.py       builds the three charts from the outputs
outputs/             CSV results for each query
tests/               7 pytest checks (CI runs on every push)
data/raw/            CMS source files
```

## Run it

```bash
pip install -r requirements.txt
python run_analysis.py
python make_charts.py
pytest -q
```

## Data sources

- CMS Provider Data Catalog: Hospital General Information
- CMS Provider Data Catalog: Hospital Readmissions Reduction Program, FY 2026

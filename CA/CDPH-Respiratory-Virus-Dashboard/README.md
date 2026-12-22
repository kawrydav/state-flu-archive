# California: CDPH Respiratory Virus Dashboard

The data behind the California Department of Public Health (CDPH) Respiratory Virus Dashboard: weekly COVID-19, flu and
RSV figures for the state, its 6 Regional Public Health Office regions, and age groups.

- **Dataset:** https://data.chhs.ca.gov/dataset/6724b36f-b89e-4fa7-9cbb-290526894511 (also listed on data.ca.gov)
- **Column descriptions:** [data dictionary](https://data.chhs.ca.gov/dataset/6724b36f-b89e-4fa7-9cbb-290526894511/resource/7b99ad5c-a9f1-45d7-bbea-798581ecac08/download/respiratory-virus-dashboard-data-dictionary.csv)
- **Source and credit:** California Department of Public Health, via the California Health and Human Services Open Data Portal, under the portal's Terms of Use.

## Why we save it

It includes flu **lab test positivity** by region (about 95,000 flu tests a week statewide in December 2026), which is
not in the CDC data FluSight uses, along with flu ER visits and admissions by region and age. Test positivity could
help California's forecasts; that is untested.

CDPH replaces the whole file each week, so earlier versions of recent weeks are lost. Each copy here keeps only rows for
the latest 16 weeks (by `WEEKENDING`); older weeks rarely change and the full file can be downloaded at any time.

## Main columns

| Column | Meaning |
|---|---|
| `WEEKENDING` | The Saturday the week ends, written month/day/year |
| `RPHO_REGION` | `California` (whole state) or one of 6 regions |
| `AGE_GRP` | `All Ages` or an age group |
| `FLU_TP`, `FLU_POSITIVES`, `FLU_TOTAL_TESTS` | Flu test positivity (%), positive tests, tests |
| `FLU_ED_VISITS` | Share of ER visits for flu (%) |
| `FLU_ADM`, `FLU_ADM_RATE` | Flu hospital admissions, and per 100,000 people |

See the data dictionary for the rest (COVID-19, RSV, vaccination, deaths).

## What we know

- **Updates:** weekly. The version published Thursday, December 18, 2026 had data through the week ending December 12, the same week as the CDC data published the day before.
- **History in the full file:** from July 2024.
- Some weeks appear more than once with slightly different values (for example December 28, 2024); we keep the file as published.

## What we don't know

- How much recent weeks are revised afterwards. Comparing copies will show this.
- Why `FLU_ADM` can differ from the CDC's count for California.

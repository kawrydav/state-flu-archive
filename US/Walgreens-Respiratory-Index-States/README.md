# All states: Walgreens Respiratory Index (states)

Weekly flu and COVID "surge scores" for each state, from Walgreens pharmacy data. The [counties version](../Walgreens-Respiratory-Index-Counties/) has the same scores by county.

- **Dashboard:** https://www.walgreens.com/seasonal/respiratory-illness-index (map: https://experience.arcgis.com/experience/c4f3f68d9c6b4eb7bd63075162e0d2fe)
- **Table we save:** https://services5.arcgis.com/cd1xypoX1AbRtEm7/arcgis/rest/services/Respiratory_Index_CountyStateData/FeatureServer/4

## Why we save it

It is a view of flu from pharmacies rather than hospitals. According to Walgreens it is built from flu and COVID test results,
antiviral prescriptions and sales of over-the-counter cold and flu products at its stores, plus CDC wastewater data.
Antiviral prescriptions follow people falling ill within days, and pharmacies see milder cases than emergency rooms.

The table holds only the latest week and is overwritten each week. We found no archive of past weeks, so it can only be tested once we have saved enough of them.

## Columns

| Column | Meaning |
|---|---|
| `STATE_FIPS`, `NAME_ABBV`, `STATE_NAME` | The state |
| `FluScore`, `CovidScore`, `OverallScore` | Surge scores (higher = more activity). Walgreens does not publish how they are calculated |
| `Cold_Flu_SalesScore` | Over-the-counter cold and flu sales score |
| `NationalFlu`, `NationalCovid`, `NationalCombined` | The national scores (same in every row) |
| `AP_State`, `COUNTRY`, `Shape__Area`, `Shape__Length` | Map details |

## What we know

- **Updates:** weekly. The copy seen on December 22, 2026 was for the week ending Saturday, December 19 (the county table's `UpdateDate`), and was edited Monday, December 21 at 20:32 UTC: two days before the CDC publishes the same week.
- **Coverage:** 50 states, DC and Puerto Rico.

## What we don't know

- How the scores are calculated, or whether Walgreens will change the method during the season.
- Whether the scores are comparable from week to week, or only rank places within a week.

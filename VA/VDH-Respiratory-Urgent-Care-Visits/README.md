# Virginia: VDH Respiratory Urgent Care Visits

Weekly urgent care visits for flu, COVID-19 and RSV by health district and region, published by the Virginia Department of Health (VDH)
from its syndromic surveillance system (ESSENCE).

- **Dataset:** https://data.virginia.gov/dataset/c03a69e8-be1c-4fc1-bf83-36f7e136525c ("Detailed Respiratory Emergency Department Visits Public Use Dataset")
- **File we save:** `t_resp_weekly_fips_zeropadded_allvisits.csv`
- **Source and credit:** Virginia Department of Health, via the Virginia Open Data Portal. The portal lists no license for this dataset.

## Why we save it

Each row is either **Emergency Department** or **Urgent Care**. CDC's ER visit data for Virginia, used in FluSight,
matches the emergency department rows here (median gap about 4% in busy weeks since fall 2023) and leaves urgent care out.
Urgent care sees about 1.4 times as many flu visits as emergency departments in Virginia, with a higher share of visits
for flu. Whether that helps forecasts is untested.

VDH replaces the whole file each week, so earlier versions of recent weeks are lost. Each copy here keeps only the
urgent care rows, for the latest 16 weeks (by `Week Ending Date`); older weeks rarely change and the full file can be downloaded at any time.

## Columns

| Column | Meaning |
|---|---|
| `Report Date` | When VDH produced the file |
| `Week Ending Date` | The Saturday the week ends, as in CDC files |
| `Health Region`, `Health District` | Where. Rows whose district equals the region name are region totals |
| `Facility Type` | Always `Urgent Care` here (the source file also has `Emergency Department` rows) |
| `Percent of ED Visits ...` | Share of all urgent care visits that are for the condition (VDH names the column "ED" anyway) |
| `Diagnosed ... Count` | Visits with that diagnosis |

`*` hides small counts, even in some region totals.

## What we know

- **Updates:** weekly. The copy of Monday, December 15, 2026 had data through the week ending December 12, the same week as CDC's ER data that Wednesday.
- **History in the full file:** from March 2020.

## What we don't know

- How much recent weeks are revised afterwards. Comparing copies will show this.

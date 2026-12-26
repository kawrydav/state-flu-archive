# US: CDC daily emergency department visits (NSSP)

Share of each day's emergency department visits that are for flu, COVID-19, RSV or any acute respiratory illness (ARI), for the
states, DC and the US. CDC publishes it from its National Syndromic Surveillance Program (NSSP).

- **Dataset:** https://data.cdc.gov/d/vjzj-u7u8 ("NSSP Emergency Department Respiratory Daily")
- **Source and credit:** Centers for Disease Control and Prevention. Public domain (U.S. Government work).

## Why we save it

CDC replaces the file with each update, so what it first said about a day is lost. The latest days are revised the most, and they are the ones
that show whether an outbreak was still speeding up at the end of the week. Each copy keeps the latest 8 weeks.

## Columns

| Column | Meaning |
|---|---|
| `date` | Day of the visits |
| `pathogen` | `Influenza`, `COVID`, `RSV` or `ARI` |
| `geography` | State, `District of Columbia` or `United States` |
| `percent_visits` | Percent of all emergency department visits that day |

## What we know

- **Updates:** weekly, on Wednesdays according to CDC, with days through the previous Saturday. The file has existed since August 2025 and starts on September 25, 2022.
- **Revisions:** in the one earlier release the Internet Archive has (days through August 1, 2026), the US share for COVID on the last three days was
  later raised by 7-9%, against about 4% for the days before.

## What we don't know

- How large the revisions are in winter. Comparing copies will show this.

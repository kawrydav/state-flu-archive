# All states: NASA POWER weather

Daily temperature and humidity at each state's center of population (50 states, DC and Puerto Rico), from NASA's
[POWER](https://power.larc.nasa.gov/) service.

- **API:** https://power.larc.nasa.gov/api/temporal/daily/point
- **Points:** [`points.csv`](points.csv), the 2020 Census centers of population
- **Source and credit:** The data was obtained from the National Aeronautics and Space Administration (NASA) Langley Research Center's Prediction Of Worldwide Energy Resources (POWER) project, funded through the NASA Earth Science Division. The data was obtained from the POWER Project's Daily API (version v2.10.6 when this was written) on the dates in each snapshot's file name. NASA asks users to [cite POWER](https://power.larc.nasa.gov/docs/referencing/) this way.

## Why we save it

Dry, cold spells are followed by faster flu growth. Adding this weather to a forecasting model looked helpful in backtests,
but those used NASA's final values. For the most recent days NASA first serves quick estimates and replaces them later,
without keeping the old ones. To know what a forecast made on a Wednesday could actually have seen, we need copies.

Each copy holds the last 30 days, so comparing copies shows how much early estimates change.

## Columns

| Column | Meaning |
|---|---|
| `location` | State abbreviation, as in `points.csv` |
| `date` | The day (UTC) |
| `T2M` | Average temperature 2 meters above ground, °C |
| `QV2M` | Specific humidity 2 meters above ground, grams of water per kilogram of air |

Empty means NASA had no value yet.

## What we don't know yet

- How often NASA updates recent days, and how long until values are final. `log.csv` and the copies will show this.
- How much the early estimates differ from the final ones.

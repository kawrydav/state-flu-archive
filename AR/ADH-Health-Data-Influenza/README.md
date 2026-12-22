# Arkansas: ADH Health Data - Influenza

Weekly counts of people hospitalized with flu, published by the Arkansas Department of Health (ADH).

- **Dashboard:** https://experience.arcgis.com/experience/ed5d59398f074a4382c1417e92a50198
- **Table we save:** https://services5.arcgis.com/vlhGQkz6fSnofVMD/arcgis/rest/services/Influenza_Date_Table/FeatureServer/0
- **Source and credit:** Arkansas Department of Health. The table carries no stated license.

## Why we save it

The table includes the week that is still in progress, while the CDC's data stops at the previous Saturday. On Wednesday,
December 16, 2026 it showed 12 hospitalizations for the week of December 13-19. If early counts like this say something about
the full week, they could improve forecasts, which are due on Wednesday nights.

To find out, we need to know what the table said on past Wednesdays. The state overwrites it, and we found no earlier copies.

## Columns

| Column | Meaning |
|---|---|
| `week` | The **Sunday** the week starts. CDC files use the Saturday it ends, so `2026-12-06` here is `2026-12-12` there |
| `total_hosp` | Flu hospitalizations |
| `total_deaths` | Flu deaths |
| `week_number` | Week of the year, as given by the source |

`0` in future weeks is a placeholder. `-1` probably means the count is too small to publish; it only shows up in quiet weeks.

## What we know

- **Updates:** probably every Wednesday around midday Central time. We had seen only one update when this was written; `log.csv` will show the real pattern.
- **Later changes:** compared with a copy from late May 2026, about half the weeks of the 2025-26 season had changed by December, in the weeks we looked at usually by 1 or 2.
- **History:** starts in the week of September 28, 2025.

## What we don't know

- **Why it differs from the CDC's count.** It is typically about 9% lower, though this varies a lot (week of December 6, 2026: 125 here, 157 at the CDC).
  Likely reasons are late or missing reports to the state, or different counting rules. None of this is confirmed.
- **Whether the partial week is useful.** On December 16 it held about a tenth of the previous week's count, so it may be too noisy.

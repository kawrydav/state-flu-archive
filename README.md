# State flu archive

Saved copies of flu data that US states publish and then overwrite.

This supports the [CDC FluSight forecasting challenge](https://github.com/cdcepi/FluSight-forecast-hub), where teams predict weekly flu
hospital admissions for each state. To test fairly whether a data source helps, you need to know what it said *at the time*,
not only its corrected values. Many state websites show only the latest version, so this repo keeps the earlier ones.

It is a companion to [flusight-locale-models](https://github.com/kawrydav/flusight-locale-models), but anyone is welcome to use it.

## What's here

| State | Dataset | Why it's saved |
|---|---|---|
| AR | [ADH Health Data - Influenza](AR/ADH-Health-Data-Influenza/) | Includes a partial count for the current week, which is later overwritten |
| CA | [CDPH Respiratory Virus Dashboard](CA/CDPH-Respiratory-Virus-Dashboard/) | Flu test positivity, ER visits and admissions by region and age; the file is replaced weekly |
| VA | [VDH Respiratory Urgent Care Visits](VA/VDH-Respiratory-Urgent-Care-Visits/) | Flu visits to urgent care, which CDC's ER data leaves out; the file is replaced weekly |
| US (all states) | [CDC daily ER visits](US/CDC-NSSP-daily-ER-visits/) | Daily flu, COVID-19 and RSV shares; the latest days are revised and the file is replaced weekly |
| US (all states) | [NASA POWER weather](US/NASA-POWER-weather/) | NASA replaces its first estimates of recent days with final values later |

A dataset is only added if its past versions can't be found elsewhere.

## Credit and removal

Each dataset belongs to the agency that publishes it, named under "Source and credit" in its README. Please credit them
if you use the data. The copies are kept for research on flu forecasting. Only data published for the public is saved here.
If you publish one of these datasets and would like it removed or credited differently, please open an issue.

## How it's organized

A dataset covering every state at once goes under `US/`.


    STATE/DATASET/README.md       where the data comes from and what we understand about it
    STATE/DATASET/dataset.toml    the address to fetch
    STATE/DATASET/log.csv         one line per saved copy: when we fetched it, and when the source says it was updated
    STATE/DATASET/snapshots/      the saved copies, named by the time we fetched them (UTC)

GitHub runs `fetch.py` several times a day (see `.github/workflows/fetch.yml`). A copy is saved only when the data has changed.

## Adding a dataset

1. Create `STATE/DATASET/` with a `README.md` and a `dataset.toml` (copy an existing one).
2. Run `python fetch.py` (Python 3.11 or newer, nothing to install).

`fetch.py` can read ArcGIS tables, CSV files and NASA POWER weather points so far. Other kinds of source need a small function added to it.

## Disclaimer

The data belongs to the agencies that publish it. This is an unofficial copy, not affiliated with or endorsed by them or the CDC.

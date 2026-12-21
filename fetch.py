"""Save a new copy of every dataset that has changed.   python fetch.py [--check]   (--check: fetch, but save nothing)"""
import csv
import io
from concurrent.futures import ThreadPoolExecutor
from datetime import timedelta
import json
import sys
import time
import tomllib
import urllib.parse
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def get_json(url, tries=4):
    for i in range(tries):
        try:
            request = urllib.request.Request(url, headers={"User-Agent": "state-flu-archive"})
            with urllib.request.urlopen(request, timeout=60) as r:
                data = json.load(r)
            if "error" in data:   # ArcGIS reports errors inside a normal reply
                raise OSError(f"source replied with an error: {data['error']}")
            return data
        except (OSError, ValueError):
            if i == tries - 1:
                raise
            time.sleep(5 * 2 ** i)


def arcgis_table(source):
    """Returns the table as rows, and when the source says it was last updated."""
    info = get_json(source["url"] + "?f=json")
    edited = info.get("editingInfo", {})
    edited = edited.get("dataLastEditDate") or edited.get("lastEditDate")
    fields = [f["name"] for f in info["fields"] if f["type"] != "esriFieldTypeOID"]
    rows, page = [], None
    while page is None or page.get("exceededTransferLimit"):
        page = get_json(source["url"] + "/query?" + urllib.parse.urlencode({
            "where": "1=1", "outFields": "*", "returnGeometry": "false", "orderByFields": source["order_by"],
            "resultOffset": len(rows), "f": "json"}))
        if not page["features"]:
            break
        rows += [[f["attributes"][k] for k in fields] for f in page["features"]]
    if not rows:
        raise ValueError("the table is empty")
    return [fields] + rows, datetime.fromtimestamp(edited / 1000, timezone.utc) if edited else None


def nasa_power_points(source):
    """Daily weather at fixed points, for the last few days. NASA's newest days are quick estimates that it later
    replaces with final values, so each copy records what was known when it was fetched."""
    points = list(csv.DictReader((source["folder"] / source["points"]).open(encoding="utf-8")))
    end = datetime.now(timezone.utc).date()
    start = end - timedelta(days=source["days"] - 1)
    params = source["parameters"]

    def one(p):
        data = get_json(source["url"] + "?" + urllib.parse.urlencode({
            "parameters": ",".join(params), "community": source["community"], "latitude": p["latitude"],
            "longitude": p["longitude"], "start": f"{start:%Y%m%d}", "end": f"{end:%Y%m%d}", "format": "JSON"}))
        values = data["properties"]["parameter"]
        missing = data.get("header", {}).get("fill_value", -999)
        days = sorted(values[params[0]])
        return [[p["location"], f"{d[:4]}-{d[4:6]}-{d[6:]}"] + ["" if values[k][d] == missing else values[k][d] for k in params]
                for d in days]

    with ThreadPoolExecutor(4) as pool:
        rows = [r for part in pool.map(one, points) for r in part]
    if not rows:
        raise ValueError("no weather returned")
    return [["location", "date"] + params] + rows, None


READERS = {"arcgis_table": arcgis_table, "nasa_power_points": nasa_power_points}


def save(folder, check=False):
    source = tomllib.loads((folder / "dataset.toml").read_text(encoding="utf-8")) | {"folder": folder}
    rows, updated = READERS[source["type"]](source)
    out = io.StringIO()
    csv.writer(out, lineterminator="\n").writerows(rows)
    text, copies = out.getvalue(), sorted((folder / "snapshots").glob("*.csv"))
    if check:
        return f"fetched {len(rows) - 1} rows, source updated {updated:%Y-%m-%d %H:%M} UTC" if updated else f"fetched {len(rows) - 1} rows"
    if copies and copies[-1].read_text(encoding="utf-8") == text:
        return "no change"
    now = datetime.now(timezone.utc)
    path = folder / "snapshots" / f"{now:%Y-%m-%dT%H%MZ}.csv"
    path.parent.mkdir(exist_ok=True)
    path.write_text(text, encoding="utf-8", newline="\n")
    log = folder / "log.csv"
    if not log.exists():
        log.write_text("fetched_utc,source_updated_utc,file,rows\n", encoding="utf-8", newline="\n")
    with log.open("a", encoding="utf-8", newline="\n") as f:
        f.write(f"{now:%Y-%m-%d %H:%M},{f'{updated:%Y-%m-%d %H:%M}' if updated else ''},{path.name},{len(rows) - 1}\n")
    return f"saved {path.name}"


def main():
    failed = False
    for config in sorted(ROOT.glob("*/*/dataset.toml")):
        name = config.parent.relative_to(ROOT).as_posix()
        try:
            print(f"{name}: {save(config.parent, '--check' in sys.argv)}")
        except Exception as e:   # one broken source must not stop the others
            failed = True
            print(f"{name}: FAILED: {e}")
    sys.exit(failed)


if __name__ == "__main__":
    main()

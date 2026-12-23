"""Download the daily flow and the 8 am river level of the Mississippi at St. Louis from the US Geological Survey.
    python3 scripts/fetch.py        (standard library only)

Writes archive/daily.csv (date, flow, flow status, river level, level status, as published) and archive/sources.json.
Uses the Survey's Water Data API (https://api.waterdata.usgs.gov/), which replaces the older WaterServices in February 2027.
"""
import datetime, hashlib, json, pathlib, time, urllib.request

ARCHIVE = pathlib.Path(__file__).resolve().parent.parent / "archive"
UA = "datahub-commons-refresh/1.0 (+https://github.com/datasets)"
API = "https://api.waterdata.usgs.gov/ogcapi/v0/collections/daily/items"
SERIES = {"flow": ("00060", "00003", "ft^3/s", 1861), "level": ("00065", "30800", "ft", 1982)}  # daily mean; reading at 08:00
STEP = 24


def get(url):
    for attempt in range(1, 6):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": UA}), timeout=180) as r:
                return json.loads(r.read())
        except Exception as e:  # noqa: BLE001 - retry network errors, then fail loudly
            if attempt == 5:
                raise SystemExit(f"fetch: {url}: {e}")
            time.sleep(10 * attempt)


today = datetime.date.today()
days = {}
for name, (parameter, statistic, unit, first) in SERIES.items():
    for start in range(first, today.year + 1, STEP):
        d = get(f"{API}?f=json&monitoring_location_id=USGS-07010000&parameter_code={parameter}&statistic_id={statistic}"
                f"&time={start}-01-01/{start + STEP - 1}-12-31&skipGeometry=true&limit=10000")
        if d["numberReturned"] >= 10000 or any(l["rel"] == "next" for l in d["links"]):
            raise SystemExit(f"fetch: more than one page for {name} from {start}")
        for f in d["features"]:
            p = f["properties"]
            if p["unit_of_measure"] != unit:
                raise SystemExit(f"fetch: {name} is in {p['unit_of_measure']}")
            if p["value"] is None:
                continue
            slot = days.setdefault(p["time"], {})
            if name in slot:
                raise SystemExit(f"fetch: two values of {name} for {p['time']}")
            q = p["qualifier"] or []
            slot[name] = (p["value"], p["approval_status"] + (" estimated" if "ESTIMATED" in str(q).upper() else ""))
        print(name, start, d["numberReturned"])
lines = ["date,flow_cfs,flow_status,level_ft,level_status"]
lines += [",".join([d, *days[d].get("flow", ("", "")), *days[d].get("level", ("", ""))]) for d in sorted(days)]
text = "\n".join(lines) + "\n"
ARCHIVE.mkdir(exist_ok=True)
(ARCHIVE / "daily.csv").write_text(text)
(ARCHIVE / "sources.json").write_text(json.dumps({"retrieved": today.isoformat(), "userAgent": UA, "files": [
    {"name": "daily.csv", "url": API + "?monitoring_location_id=USGS-07010000", "series": {k: {"parameter": v[0], "statistic": v[1], "unit": v[2]} for k, v in SERIES.items()},
     "rows": len(days), "bytes": len(text.encode()), "sha256": hashlib.sha256(text.encode()).hexdigest()}]}, indent=2) + "\n")
print(len(days), "days to", max(days))

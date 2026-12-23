"""Build data/ from archive/daily.csv: the daily flow and river level, and one row per year.
    python3 scripts/build.py        (standard library only)
"""
import csv, datetime, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
FLOOD = 30  # feet: the National Weather Service's flood stage at St. Louis


def stop(msg):
    raise SystemExit("build: " + msg)


def status(s):
    return s.lower().replace("approved estimated", "estimated").replace("provisional estimated", "provisional")


days = list(csv.DictReader(open(ROOT / "archive" / "daily.csv")))
out, year = [], {}
for r in days:
    flow, level = r["flow_cfs"], r["level_ft"]
    if flow and not 10000 < float(flow) < 1500000 or level and not -8 < float(level) < 60:
        stop(f"odd value on {r['date']}: {flow} {level}")
    out.append([r["date"], f"{float(flow):.0f}" if flow else "", status(r["flow_status"]), f"{float(level):.2f}" if level else "", status(r["level_status"])])
    y = year.setdefault(int(r["date"][:4]), {"flow": [], "level": []})
    if flow:
        y["flow"].append((float(flow), r["date"]))
    if level:
        y["level"].append((float(level), r["date"]))
if len(out) < 60000 or out[0][0] != "1861-01-01" or [o[0] for o in out] != sorted({o[0] for o in out}):
    stop(f"{len(out)} days from {out[0][0]}")
if (datetime.date.today() - datetime.date.fromisoformat(out[-1][0])).days > 45:
    stop(f"nothing since {out[-1][0]}")

rows = []
for y, d in sorted(year.items()):
    length = 366 if y % 4 == 0 and (y % 100 or y % 400 == 0) else 365
    row = [y, len(d["flow"])]
    if d["flow"]:
        low, high = min(d["flow"]), max(d["flow"], key=lambda x: x[0])
        row += [f"{sum(v for v, _ in d['flow']) / len(d['flow']):.0f}" if len(d["flow"]) == length else "", f"{low[0]:.0f}", low[1], f"{high[0]:.0f}", high[1]]
    else:
        row += [""] * 5
    if len(d["level"]) >= 300 or y == max(year) and d["level"]:
        low, high = min(d["level"]), max(d["level"], key=lambda x: x[0])
        row += [len(d["level"]), f"{low[0]:.2f}", low[1], f"{high[0]:.2f}", high[1], sum(v >= FLOOD for v, _ in d["level"])]
    else:
        row += [len(d["level"]) or ""] + [""] * 5
    rows.append([*row, "before USGS" if y < 1933 else "USGS from March" if y == 1933 else "USGS", "yes" if len(d["flow"]) == length else "no"])
if sum(r[-1] == "yes" for r in rows) < 160:
    stop("too many incomplete years")


def write(name, head, table):
    (ROOT / "data").mkdir(exist_ok=True)
    with open(ROOT / "data" / name, "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(head)
        w.writerows(table)
    print(name, len(table), (ROOT / "data" / name).stat().st_size)


write("daily.csv", ["date", "flow_cubic_feet_per_second", "flow_status", "river_level_feet", "river_level_status"], out)
write("yearly.csv", ["year", "days_with_flow", "mean_flow", "lowest_flow", "lowest_flow_date", "highest_flow", "highest_flow_date",
                     "days_with_level", "lowest_level", "lowest_level_date", "highest_level", "highest_level_date", "days_at_flood_stage", "measured_by", "complete_flow_year"], rows)

"""Print the figures quoted in README.md and the chart titles, from data/.
    python3 scripts/facts.py
"""
import csv, pathlib

D = pathlib.Path(__file__).resolve().parent.parent / "data"
Y = list(csv.DictReader(open(D / "yearly.csv")))
days = list(csv.DictReader(open(D / "daily.csv")))
mean = {int(r["year"]): int(r["mean_flow"]) for r in Y if r["mean_flow"]}
since = sorted(((v, y) for y, v in mean.items() if y >= 1934), reverse=True)
print("latest day", days[-1]["date"], "| years with a full record of flow", len(mean))
print("highest years since 1934", since[:5], "| lowest", since[-3:], "| highest before 1933", max((v, y) for y, v in mean.items() if y < 1933))
print("m3/s in 2019", round(mean[2019] * 0.0283168), "| Olympic pools of 2,500 m3 a second", round(mean[2019] * 0.0283168 / 2500, 2))
avg = lambda a, b: sum(mean[y] for y in range(a, b + 1)) / (b - a + 1)
print("average 1934-1980", round(avg(1934, 1980)), "| 1981-2025", round(avg(1981, 2025)), f"| change {100 * (avg(1981, 2025) / avg(1934, 1980) - 1):.0f}%")
flow = sorted(((int(r["flow_cubic_feet_per_second"]), r["date"]) for r in days if r["flow_cubic_feet_per_second"]), reverse=True)
print("highest days", flow[:3], "| lowest", flow[-3:])
level = sorted((float(r["river_level_feet"]), r["date"]) for r in days if r["river_level_feet"])
print("lowest levels", level[:3], [x for x in level if x[1] >= "1990"][:3], "| highest", level[-2:])
print("mornings at flood stage", sorted(((int(r["days_at_flood_stage"]), r["year"]) for r in Y if r["days_at_flood_stage"]), reverse=True)[:4])
print("lowest level each year", {r["year"]: r["lowest_level"] for r in Y if r["lowest_level"]})

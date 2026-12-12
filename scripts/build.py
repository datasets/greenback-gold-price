"""Build data/ from EH.net's Greenback series (archive/greenback.txt).

Run: python3 scripts/build.py
"""
import collections
import csv
import datetime
import os
from decimal import Decimal, ROUND_HALF_UP

ROOT = os.path.join(os.path.dirname(__file__), "..")

rows = []
for line in open(os.path.join(ROOT, "archive", "greenback.txt")):
    parts = line.split()
    if len(parts) != 5 or not parts[0].isdigit():
        continue
    _, ymd, day, high, low = parts
    date = datetime.date(1800 + int(ymd[:2]), int(ymd[2:4]), int(ymd[4:6]))
    assert date.isoweekday() == int(day), (ymd, day)  # the file's day code agrees with the calendar
    high, low = float(high), float(low)
    assert 0 < low <= high <= 100.5, ymd
    rows.append((date, high, low))

dates = [r[0] for r in rows]
assert dates == sorted(dates) and len(set(dates)) == len(dates)

with open(os.path.join(ROOT, "data", "greenback-daily.csv"), "w", newline="") as f:
    w = csv.writer(f, lineterminator="\n")
    w.writerow(["date", "high", "low"])
    for d, h, l in rows:
        w.writerow([d.isoformat(), f"{h:g}", f"{l:g}"])

months = collections.OrderedDict()
for d, h, l in rows:
    months.setdefault(d.strftime("%Y-%m"), []).append((h, l))
with open(os.path.join(ROOT, "data", "greenback-monthly.csv"), "w", newline="") as f:
    w = csv.writer(f, lineterminator="\n")
    w.writerow(["month", "date", "high", "low", "average", "trading_days"])
    for m, v in months.items():
        # exact decimal mean of daily midpoints, rounded half-up to 2 places
        avg = sum((Decimal(repr(h)) + Decimal(repr(l))) / 2 for h, l in v) / len(v)
        avg = avg.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
        w.writerow([m, m + "-01", f"{max(h for h, _ in v):g}", f"{min(l for _, l in v):g}", avg, len(v)])

print(len(rows), "days,", len(months), "months,", rows[0][0], "to", rows[-1][0])

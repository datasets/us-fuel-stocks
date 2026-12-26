#!/usr/bin/env python3
"""US stocks of gasoline, diesel, jet fuel and other oil products, weekly since 1990, from the US Energy Information Administration.

pip install xlrd==2.0.1
python3 scripts/build.py            fetch, save in archive/, build data/
python3 scripts/build.py --offline  rebuild from archive/
Then python3 scripts/guard.py ... (see .github/workflows/update.yml) compares with the published version.
"""
import csv, datetime, gzip, re, sys, time, urllib.request
from pathlib import Path
import xlrd
ROOT = Path(__file__).resolve().parent.parent
live = "--offline" not in sys.argv
def workbook(url):
    raw_file = ROOT / "archive" / (url.rsplit("/", 1)[1].lower() + ".gz")
    if live:
        req = urllib.request.Request(url, headers={"User-Agent": "DataHub (+https://datahub.io)"})
        for i in range(5):
            try: raw = urllib.request.urlopen(req, timeout=180).read(); break
            except OSError:
                if i == 4: raise
                time.sleep(15 * (i + 1))
        raw_file.write_bytes(gzip.compress(raw, 9, mtime=0))
    book = xlrd.open_workbook(file_contents=gzip.decompress(raw_file.read_bytes())); s = book.sheet_by_name("Data 1")
    days = [xlrd.xldate_as_datetime(s.cell_value(r, 0), book.datemode).date().isoformat() for r in range(3, s.nrows)]
    out = {}
    for c in range(1, s.ncols):
        h = re.sub(r"\s+", " ", str(s.cell_value(2, c))).strip(); assert h not in out, ("heading twice", h)
        out[h] = {d: s.cell_value(r + 3, c) for r, d in enumerate(days) if s.cell_type(r + 3, c) == xlrd.XL_CELL_NUMBER}
    return days, out
def write(name, rows):
    with open(ROOT / "data" / f"{name}.csv", "w", newline="") as h:
        w = csv.DictWriter(h, list(rows[0]), lineterminator="\n"); w.writeheader(); w.writerows(rows)
URL = "https://www.eia.gov/dnav/pet/xls/PET_STOC_WSTK_DCU_NUS_W.xls"
W = "Weekly U.S. "; U = " (Thousand Barrels)"
COLS = {"gasoline": W + "Ending Stocks of Total Gasoline" + U, "diesel_and_heating_oil": W + "Ending Stocks of Distillate Fuel Oil" + U, "jet_fuel": W + "Ending Stocks of Kerosene-Type Jet Fuel" + U,
        "propane": W + "Propane and Propylene Ending Stocks Excluding Propylene at Terminal" + U, "ethanol": W + "Ending Stocks of Fuel Ethanol" + U, "heavy_fuel_oil": W + "Ending Stocks of Residual Fuel Oil" + U,
        "crude_oil_commercial": W + "Ending Stocks excluding SPR of Crude Oil" + U, "crude_oil_reserve": W + "Ending Stocks of Crude Oil in SPR" + U,
        "all_oil_without_reserve": W + "Ending Stocks excluding SPR of Crude Oil and Petroleum Products" + U, "all_oil": W + "Ending Stocks of Crude Oil and Petroleum Products" + U}
START = {"propane": "2015-01-02", "ethanol": "2010-06-04"}; FIRST = "1990-01-05"   # the others all run from the first week of 1990
RANGE = {"gasoline": (150, 320), "diesel_and_heating_oil": (60, 230), "jet_fuel": (20, 80), "propane": (15, 160), "ethanol": (8, 45), "heavy_fuel_oil": (10, 80), "crude_oil_commercial": (200, 650), "crude_oil_reserve": (0, 800), "all_oil_without_reserve": (800, 1600), "all_oil": (1000, 2300)}
days, got = workbook(URL)
lost = [h for h in COLS.values() if h not in got]; assert not lost, ("headings or unit changed", lost)
days = [d for d in days if d >= FIRST]; D = datetime.date.fromisoformat
assert len(days) >= 1929 and days[0] == FIRST and all((D(b) - D(a)).days == 7 for a, b in zip(days, days[1:])), ("weeks missing", len(days), days[0], days[-1])
if live: assert (datetime.date.today() - D(days[-1])).days <= 21, ("source has stopped", days[-1])
rows = []
for d in days:
    r = {"week": d}
    for c, h in COLS.items():
        if d < START.get(c, FIRST): r[c] = ""; continue
        v = got[h].get(d); assert v is not None, ("blank", c, d)
        assert RANGE[c][0] <= v / 1000 <= RANGE[c][1], ("implausible", c, d, v); r[c] = f"{v / 1000:.3f}"   # million barrels
    f = lambda c: float(r[c] or 0)
    assert abs(f("all_oil") - f("all_oil_without_reserve") - f("crude_oil_reserve")) < .2, ("total and reserve do not add up", r)
    assert f("gasoline") + f("diesel_and_heating_oil") + f("jet_fuel") + f("heavy_fuel_oil") + f("crude_oil_commercial") + f("ethanol") + f("propane") < f("all_oil_without_reserve"), ("parts above the total", r)
    rows.append(r)
write("weekly", rows); print("weekly", len(rows), "rows to", rows[-1])

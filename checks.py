"""Consistency checks on sheet 'Ext Fig. 10b-c' that need no generator except where stated.

Reads ext_fig_10b_c.csv, compare.csv (written by replay.py) and
screen/workbook_seed42_search.txt (written by search_workbook.py). Needs scipy.
"""

import csv
from decimal import Decimal
from pathlib import Path

import numpy as np
from scipy import stats

HERE = Path(__file__).resolve().parent
rows = list(csv.DictReader(open(HERE / "ext_fig_10b_c.csv", encoding="utf-8")))
COLS = ["wild type", "side-IInull", "Control KK", "UAS-beat-VI RNAi KK", "Control GD", "UAS-beat-VI RNAi GD"]
text = {c: [r[c] for r in rows if r[c] != ""] for c in COLS}
val = {c: np.array([float(t) for t in text[c]]) for c in COLS}
cmp_rows = list(csv.DictReader(open(HERE / "compare.csv", encoding="utf-8")))
gen = {r["cell"]: float(r["generated"]) for r in cmp_rows}
pub = {r["cell"]: r["published"] for r in cmp_rows}
LETTER = {"Control KK": "D", "UAS-beat-VI RNAi KK": "E", "UAS-beat-VI RNAi GD": "G"}
PAIRS = [("wild type", "side-IInull", "0.3884", "control vs side-II null"),
         ("Control KK", "UAS-beat-VI RNAi KK", "0.149", "UAS-control vs UAS-beat-VI RNAi KK"),
         ("Control GD", "UAS-beat-VI RNAi GD", "0.2956", "UAS-control vs UAS-beat-VI RNAi GD")]


def welch(x, y):
    return stats.ttest_ind(x, y, equal_var=False)


def ndec(t):
    return max(0, -Decimal(t).as_tuple().exponent)


print("1. Group sizes. Legend: 'controls (n = 12) vs side-II null (n = 12)', "
      "'control RNAi (n = 13, 14) vs two beat-VI RNAi (n = 12, 12)'.")
print("   sheet: " + ", ".join(f"{c} {len(val[c])}" for c in COLS))

print("\n2. Legend P values recomputed from the sheet (Welch's unpaired t-test, two-sided):")
for a, b, p_leg, label in PAIRS:
    t = welch(val[a], val[b])
    print(f"   {label}: t = {t.statistic:.3f}, df = {t.df:.2f}, P = {t.pvalue:.4f} (legend: P = {p_leg})")

print("\n3. Generated cells that differ from the published value (compare.csv):")
for cell in ["D2", "E6", "G3", "D7"]:
    g, p = gen[cell], pub[cell]
    d = float(p) - g
    shifted = [k for k in (100, -100) if round(g + k, ndec(p)) == float(p)]
    note = (f"published = round(generated {'+' if shifted[0] > 0 else '-'} 100, {ndec(p)})" if shifted
            else "no shift by a whole hundred reproduces it")
    print(f"   {cell}: published {p}, generated {g:.4f}, difference {d:+.4f}; {note}")

print("\n4. Welch P values if the four cells above held the generated values instead:")
restored = {c: val[c].copy() for c in COLS}
for c, letter in LETTER.items():
    for i, t in enumerate(text[c]):
        cell = f"{letter}{i + 2}"
        if cell in ("D2", "E6", "G3", "D7"):
            restored[c][i] = gen[cell]
for a, b, p_leg, label in PAIRS[1:]:
    print(f"   {label}: P = {welch(restored[a], restored[b]).pvalue:.4f} (published sheet: "
          f"{welch(val[a], val[b]).pvalue:.4f})")
print(f"   UAS-beat-VI RNAi KK vs Control KK with only D7 kept as published: "
      f"P = {welch(np.where(np.arange(13) == 5, val['Control KK'], restored['Control KK']), restored['UAS-beat-VI RNAi KK']).pvalue:.4f}")

print("\n5. Decimal places stored per column:")
for c in COLS:
    counts = {}
    for t in text[c]:
        counts[ndec(t)] = counts.get(ndec(t), 0) + 1
    print(f"   {c}: " + ", ".join(f"{n} cells with {k} decimals" for k, n in sorted(counts.items())))

print("\n6. Means and SDs (published sheet):")
for c in COLS:
    print(f"   {c}: mean {val[c].mean():.2f}, SD {val[c].std(ddof=1):.2f}, range {val[c].min():g}-{val[c].max():g}")

print("\n7. Seed-42 search of the whole workbook (screen/workbook_seed42_search.txt):")
lines = (HERE / "screen" / "workbook_seed42_search.txt").read_text(encoding="utf-8").splitlines()
print("   " + lines[0])
print("   " + lines[1])
sheets = sorted({ln.split(":")[0].strip().rsplit(" ", 1)[0] for ln in lines[2:] if ln.startswith("  ") and "draws" in ln and "a =" in ln})
print(f"   sheets with a hit: {', '.join(sheets)}")
for ln in lines:
    if ln.startswith("  ") and "at most" in ln:
        print("   " + ln.strip())

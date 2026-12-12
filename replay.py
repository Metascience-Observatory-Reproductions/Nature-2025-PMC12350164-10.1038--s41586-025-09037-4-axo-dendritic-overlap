"""Regenerate three columns of the Source Data sheet 'Ext Fig. 10b-c' with NumPy and compare
every cell with the published value.

Recipe (NumPy legacy global generator, seed 42; see README "Finding"):

    np.random.seed(42)
    np.random.normal(size=50)                          # draws 0-49
    rnai_kk = np.random.normal(177.984, 59.615, 12)    # draws 50-61 -> 'UAS-beat-VI RNAi KK', E2:E13
    rnai_gd = np.random.normal(164.2139, 49.503, 12)   # draws 62-73 -> 'UAS-beat-VI RNAi GD', G2:G13
    ctrl_kk = np.random.normal(196.7176, 53.9102, 13)  # draws 74-86 -> 'Control KK',          D2:D14

A cell is reproduced when the published value equals the generated value rounded to the
published number of decimals (3 here). Writes compare.csv. Exits non-zero if any cell that
README lists as reproduced is not.
"""

import csv
import sys
from decimal import Decimal
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent

np.random.seed(42)
np.random.normal(size=50)
GEN = {
    # column header: (sheet column, first stream position, generated values)
    "UAS-beat-VI RNAi KK": ("E", 50, np.random.normal(177.984, 59.615, 12)),
    "UAS-beat-VI RNAi GD": ("G", 62, np.random.normal(164.2139, 49.503, 12)),
    "Control KK": ("D", 74, np.random.normal(196.7176, 53.9102, 13)),
}

# Cells that do not equal the generated value at the printed precision (README "Not explained").
NOT_REPRODUCED = {"D2", "D7", "E6", "G3"}

rows = list(csv.DictReader(open(HERE / "ext_fig_10b_c.csv", encoding="utf-8")))
out = []
ok = fail = expected_miss = 0
per_col = {}
for col, (letter, start, gen) in GEN.items():
    cells = [(int(r["sheet_row"]), r[col]) for r in rows if r[col] != ""]
    assert len(cells) == len(gen), (col, len(cells), len(gen))
    for k, ((sheet_row, text), g) in enumerate(zip(cells, gen)):
        cell = f"{letter}{sheet_row}"
        pub = float(text)
        dec = max(0, -Decimal(text).as_tuple().exponent)
        hit = round(float(g), dec) == pub
        d = pub - float(g)
        out.append({"cell": cell, "column": col, "sheet_row": sheet_row,
                    "stream_position": start + k, "published": text,
                    "generated": repr(float(g)), "diff": "0" if d == 0 else f"{d:.2e}"})
        c = per_col.setdefault(col, [0, 0])
        c[1] += 1
        if cell in NOT_REPRODUCED:
            expected_miss += 1
            if hit:
                print(f"{cell}: listed as not reproduced but it is")
                fail += 1
        elif hit:
            ok += 1
            c[0] += 1
        else:
            print(f"MISMATCH {cell}: published {text}, generated {g!r}")
            fail += 1

with open(HERE / "compare.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, list(out[0]))
    w.writeheader()
    w.writerows(sorted(out, key=lambda r: (r["cell"][0], r["sheet_row"])))

for col, (letter, start, gen) in GEN.items():
    k, n = per_col[col]
    print(f"{col} ({letter}, draws {start}-{start + len(gen) - 1}): {k} of {n} cells reproduced")
print(f"not reproduced (listed in README): {', '.join(sorted(NOT_REPRODUCED))}")
print(f"{ok} of {ok + fail} claimed cells reproduced at the printed precision "
      f"({ok + fail + expected_miss} cells generated, {expected_miss} not reproduced).")
sys.exit(1 if fail else 0)

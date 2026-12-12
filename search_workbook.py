"""Search every numeric column of the Source Data workbook for runs of 5 consecutive values
that are an affine image (a + b * draw) of 5 consecutive draws of NumPy seed 42, normal or
uniform, at stream positions 0-2999 (largest residual at most 0.0005 and at most 2e-5 of the
window's range). Then, for each column of sheet 'Ext Fig. 10b-c' that replay.py does not
regenerate, find the largest number of its cells that any single line a + b * draw through two
of its cells (seed-42 normal draws 0-999, any offset) reproduces within half the cell's printed
rounding step (0.5 for whole numbers, 0.05 for one decimal, 0.0005 for three).

Needs the workbook in sources/ (README, "How to reproduce", step 1) and openpyxl. The output
is saved in screen/workbook_seed42_search.txt.
"""

import itertools
from pathlib import Path

import numpy as np
import openpyxl

HERE = Path(__file__).resolve().parent
BOOK = HERE / "sources" / "2024-09-18368B-f1-4;sf1-4&6-11.xlsx"
N, W = 3000, 5
STREAMS = {"normal": np.random.RandomState(42).standard_normal(N),
           "uniform": np.random.RandomState(42).random_sample(N)}
WIN = {k: np.lib.stride_tricks.sliding_window_view(v, W) for k, v in STREAMS.items()}

wb = openpyxl.load_workbook(BOOK, read_only=True, data_only=True)
n_cols = n_windows = 0
hits = []
sheet_cols = {}
for ws in wb.worksheets:
    rows = list(ws.iter_rows(values_only=True))
    width = max((len(r) for r in rows), default=0)
    for j in range(width):
        vals = [(i + 1, r[j]) for i, r in enumerate(rows)
                if j < len(r) and isinstance(r[j], (int, float)) and not isinstance(r[j], bool)]
        if ws.title == "Ext Fig. 10b-c":
            sheet_cols[openpyxl.utils.get_column_letter(j + 1)] = (rows[0][j], vals)
        if len(vals) < W:
            continue
        n_cols += 1
        v = np.array([x for _, x in vals], float)
        for s in range(len(v) - W + 1):
            seg = v[s:s + W]
            if np.ptp(seg) == 0:
                continue
            n_windows += 1
            for name, Z in WIN.items():
                zc = Z - Z.mean(1, keepdims=True)
                b = (zc @ (seg - seg.mean())) / (zc * zc).sum(1)
                a = seg.mean() - b * Z.mean(1)
                res = np.abs(a[:, None] + b[:, None] * Z - seg).max(1)
                for o in np.where((res <= 0.0005 + 1e-9) & (res <= 2e-5 * np.ptp(seg)))[0]:
                    col = openpyxl.utils.get_column_letter(j + 1)
                    hits.append((ws.title, f"{col}{vals[s][0]}:{col}{vals[s + W - 1][0]}", name, int(o), a[o], b[o]))

print(f"{n_cols} numeric columns with >= {W} values, {n_windows} windows of {W} consecutive values, "
      f"seed 42 normal and uniform draws 0-{N - 1}")
print(f"windows equal to a + b * draws (largest residual <= 0.0005 and <= 2e-5 of the window's range): {len(hits)}")
for h in hits:
    print(f"  {h[0]} {h[1]}: {h[2]} draws {h[3]}-{h[3] + W - 1}, a = {h[4]:.4f}, b = {h[5]:.4f}")

print("\nBest single line a + b * draw (seed-42 normal draws 0-999) through the other columns of 'Ext Fig. 10b-c'")
z = STREAMS["normal"][:1000]
for col in ["A", "B", "F"]:
    head, vals = sheet_cols[col]
    v = np.array([x for _, x in vals], float)
    tol = np.array([0.5 * 10.0 ** -(len(repr(x).split(".")[1]) if "." in repr(x) else 0) for _, x in vals]) + 1e-9
    L, best = len(v), (0, None)
    for o in range(len(z) - L):
        zz = z[o:o + L]
        for i, k in itertools.combinations(range(L), 2):
            b = (v[k] - v[i]) / (zz[k] - zz[i])
            a = v[i] - b * zz[i]
            n = int((np.abs(a + b * zz - v) <= tol).sum())
            if n > best[0]:
                best = (n, o)
    print(f"  {col} '{head}': at most {best[0]} of {L} cells on one line (the two cells that define it included)")

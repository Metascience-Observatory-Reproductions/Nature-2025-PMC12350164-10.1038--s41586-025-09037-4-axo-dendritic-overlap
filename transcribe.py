"""Transcribe sheet 'Ext Fig. 10b-c' of the Source Data workbook into ext_fig_10b_c.csv.

Needs the workbook in sources/ (see README, "How to reproduce", step 1) and openpyxl.
Writes one row per sheet row, with the sheet's own column headers and the stored values
exactly as Excel holds them (repr of the float).
"""

import csv
from pathlib import Path

import openpyxl

HERE = Path(__file__).resolve().parent
BOOK = HERE / "sources" / "2024-09-18368B-f1-4;sf1-4&6-11.xlsx"
SHEET = "Ext Fig. 10b-c"
COLS = ["A", "B", "D", "E", "F", "G"]   # column C is empty

ws = openpyxl.load_workbook(BOOK, data_only=True)[SHEET]
header = [ws[f"{c}1"].value for c in COLS]
rows = []
for r in range(2, ws.max_row + 1):
    vals = [ws[f"{c}{r}"].value for c in COLS]
    if all(v is None for v in vals):
        continue
    rows.append([r] + ["" if v is None else repr(v) for v in vals])

with open(HERE / "ext_fig_10b_c.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerow(["sheet_row"] + header)
    w.writerows(rows)
print(f"{len(rows)} rows, columns {header}")

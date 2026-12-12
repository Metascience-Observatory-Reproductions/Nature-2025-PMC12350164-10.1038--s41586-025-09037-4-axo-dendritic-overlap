"""Print the README's published vs generated table from compare.csv."""

import csv
from pathlib import Path

HERE = Path(__file__).resolve().parent
rows = list(csv.DictReader(open(HERE / "compare.csv", encoding="utf-8")))
by = {(r["column"], int(r["sheet_row"])): r for r in rows}
COLS = [("Control KK", "D"), ("UAS-beat-VI RNAi KK", "E"), ("UAS-beat-VI RNAi GD", "G")]
NOT_REPRODUCED = {"D2", "D7", "E6", "G3"}

out = ['<table>', '<tr><th rowspan="2">sheet row</th>'
       + "".join(f'<th colspan="3">{c} (column {L})</th>' for c, L in COLS) + "</tr>",
       "<tr>" + "<th>draw</th><th>published</th><th>generated</th>" * len(COLS) + "</tr>"]
for sr in range(2, 15):
    cells = [f"<td>{sr}</td>"]
    for c, L in COLS:
        r = by.get((c, sr))
        if r is None:
            cells.append("<td></td><td></td><td></td>")
            continue
        dec = len(r["published"].split(".")[1]) if "." in r["published"] else 0
        g = f"{round(float(r['generated']), max(dec, 3)):.{max(dec, 3)}f}"
        p = r["published"]
        if r["cell"] in NOT_REPRODUCED:
            p = f"<b>{p}</b>"
        cells.append(f"<td>{r['stream_position']}</td><td>{p}</td><td>{g}</td>")
    out.append("<tr>" + "".join(cells) + "</tr>")
out.append("</table>")
print("\n".join(out))


"""A2, Chapter 11, fig:tp-omega-bounds. Upper bounds for the exponent omega of matrix multiplication, by year.

Each dot is a published bound omega < value; the step line is the best bound known in each year. The data, with the
title of each paper, are in data/omega.csv: Strassen 1969 (log2 7), Pan 1978, Bini, Capovani, Lotti and Romani 1979,
Schonhage 1981, Romani 1981, Coppersmith and Winograd 1981 and 1990, Strassen 1986, Stothers 2010, Vassilevska
Williams 2012, Le Gall 2014, Alman and Vassilevska Williams 2021, Duan, Wu and Zhou 2023, Vassilevska Williams, Xu,
Xu and Zhou 2024, and Alman, Duan, Vassilevska Williams, Xu, Xu and Zhou 2025. The program reads the file, checks that log2 7 = 2.8074 to four places and that the best bounds
go down, and labels the first point, the point of 1990 and the last point.
"""

import csv
import math
from pathlib import Path

from mhb.figlib import WIDE, figure, style


def load():
    """The rows of data/omega.csv as (year, bound, label); only the first, the 1990 and the last row get a label."""
    with open(Path(__file__).parent / "data" / "omega.csv", newline="", encoding="utf-8") as f:
        rows = [(int(r["year"]), float(r["bound"]), r["authors"]) for r in csv.DictReader(f)]
    out = []
    for k, (y, v, _) in enumerate(rows):
        name = "Strassen" if k == 0 else "Coppersmith, Winograd" if y == 1990 else str(y) if k == len(rows) - 1 else ""
        out.append((y, v, name))
    return out


DATA = load()
assert len(DATA) == 15 and DATA[-1][:2] == (2025, 2.371339)
assert abs(math.log2(7) - DATA[0][1]) < 5e-5
BEST = []
for y, v, _ in DATA:
    BEST.append((y, min(v, BEST[-1][1]) if BEST else v))
assert all(b[1] < a[1] for a, b in zip(BEST, BEST[1:], strict=False))

ALT = ("A plot with the year from 1965 to 2026 across and the bound on omega from 2 to 3 up. A dot at 1969 sits at "
       "2.807, the bound of Strassen. The dots fall fast to about 2.5 by 1981 and to 2.376 in 1990, and after that they "
       "stay at about 2.37, coming down by small steps to 2.3713 in 2025. The bottom edge at 2 is the lower bound, "
       "and a dashed line at 3 marks the school method.")


@figure("a2-tp-omega-bounds", size=(WIDE, 2.4), aspect="auto", alt=ALT)
def omega_bounds(c):
    c.axes(1965, 2026, 2.0, 3.0, xlabel=r"\text{year}", ylabel="", xticks=[1970, 1980, 1990, 2000, 2010, 2020],
           yticks=[2.0, 2.2, 2.4, 2.6, 2.8, 3.0], yticklabels=["2", "2.2", "2.4", "2.6", "2.8", "3"], grid=True,
           origin=(1965, 2.0), zero="", over=0.08)
    c.text((1965, 3.1), "bound on the exponent", pos="right", size="footnotesize")
    c.segment((1965, 3.0), (2026, 3.0), color="muted", width=style.CTRL, dash="dashed")
    c.text((2025, 2.97), "school method, $n^3$", pos="below left", size="footnotesize")
    c.text((2025, 2.03), r"lower bound $\omega \geq 2$", pos="above left", size="footnotesize")
    pts = []
    for (y, v), (y2, _) in zip(BEST, BEST[1:] + [(2026, 0)], strict=True):
        pts += [(y, v), (y2, v)]
    c.polyline(pts, color="accent", width=style.CURVE)
    for y, v, name in DATA:
        c.point((y, v), color="accent", r=1.6)
        if name:
            c.text((y, v), f"{name}, {v:.4f}" if name != "2025" else f"{v:.6f}", pos="above right",
                   size="footnotesize")

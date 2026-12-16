"""G1, Chapter 6, fig:sax-finite. The topologies on n points counted by the separation conditions they satisfy.

The data are in data/sax-classify.csv, printed on server3 by the Go program of Section 6.2 with
`FINITETOP_CSV=1 go test -run TestClassifyTable -v ./G1/finitetop` (from examples/). Its columns are the number of all
topologies, of the T0 ones, of the T1 ones, of those that separate points from closed sets (column regular) and of
those that separate disjoint closed sets (column normal); the last two do not ask for T1. The program checks the
counts of all topologies against data/tsp-count.csv, the T0 counts against the partial orders 1, 3, 19, 219, 4231,
the point and closed set counts against the Bell numbers 1, 2, 5, 15, 52, and that only one topology is T1. It checks
that each count is at most the count of all topologies, and that the point and closed set count is at most the
closed set count (in a finite space each closed set is a finite union of closures of points). Then it draws, for each
n, five bars of height log10 of the count.
"""

import csv
import math
from pathlib import Path

from mhb.figlib import FULL, figure, tint

HERE = Path(__file__).parent / "data"
with open(HERE / "sax-classify.csv") as f:
    ROWS = [{k: int(v) for k, v in r.items()} for r in csv.DictReader(f)]
with open(HERE / "tsp-count.csv") as f:
    ALL = {int(r["n"]): int(r["topologies"]) for r in csv.DictReader(f)}
assert [r["n"] for r in ROWS] == [1, 2, 3, 4, 5]
assert all(r["topologies"] == ALL[r["n"]] for r in ROWS)
assert [r["t0"] for r in ROWS] == [1, 3, 19, 219, 4231]
assert [r["regular"] for r in ROWS] == [1, 2, 5, 15, 52]
assert all(r["t1"] == 1 for r in ROWS)
assert all(max(r["t0"], r["normal"]) <= r["topologies"] and r["regular"] <= r["normal"] for r in ROWS)

BARS = [("topologies", "all", "series1"), ("normal", "closed sets", "series2"), ("t0", "T0", "series3"),
        ("regular", "points and closed sets", "series4"), ("t1", "T1", "series5")]

ALT = ("A grouped bar chart on a log scale. For n from 1 to 5 there are five bars: all topologies (1, 4, 29, 355, "
       "6942), those that separate closed sets (1, 4, 26, 255, 3642), the T0 topologies (1, 3, 19, 219, 4231), those "
       "that separate points from closed sets (1, 2, 5, 15, 52), and the T1 topologies (1 for each n).")

BW = 0.15


@figure("g1-sax-finite", size=(FULL, 2.5), aspect="auto", alt=ALT)
def finite(c):
    c.axes(0.4, 5.6, 0, 4.6, xlabel="n", ylabel=r"\log_{10}", xticks=range(1, 6), yticks=range(5),
           grid=False, origin=(0.4, 0), zero="")
    for r in ROWS:
        n = r["n"]
        for i, (key, _, color) in enumerate(BARS):
            x = n + (i - 2) * BW
            h = math.log10(r[key])
            if h > 0:
                c.path([(x - BW / 2, 0), (x + BW / 2, 0), (x + BW / 2, h), (x - BW / 2, h)], color=color,
                       width=0.5, closed=True, fill=tint(color, 0.45))
            else:
                c.segment((x - BW / 2, 0.02), (x + BW / 2, 0.02), color=color, width=1.4)
        c.label((n - 2 * BW, math.log10(r["topologies"])), str(r["topologies"]), pos="above",
                size="scriptsize")
    for i, (_, words, color) in enumerate(BARS):
        y = 4.4 - 0.32 * i
        c.path([(0.6, y - 0.1), (0.75, y - 0.1), (0.75, y + 0.1), (0.6, y + 0.1)], color=color, width=0.5,
               closed=True, fill=tint(color, 0.45))
        if words in ("T0", "T1"):
            c.label((0.8, y), "T_" + words[1], pos="right", size="scriptsize", gap=1)
        else:
            c.text((0.8, y), words, pos="right", size="scriptsize", gap=1)

"""G1, Chapter 1, fig:tsp-count. The number of topologies on a set of n points, for n = 0 to 7, on a log scale.

The data are in data/tsp-count.csv, printed on server3 by the Go program of Section 1.4 with
`FINITETOP_CSV=1 go test -run TestCountTable -v ./G1/finitetop` (from examples/). The program reads the file, checks the
first values 1, 1, 4, 29 against the count by hand of Section 1.1, checks that each count is at least the previous one,
and draws a bar of height log10 of the count for each n, with the count written over the bar.
"""

import csv
import math
from pathlib import Path

from mhb.figlib import FULL, figure, tint

with open(Path(__file__).parent / "data" / "tsp-count.csv") as f:
    ROWS = [(int(r["n"]), int(r["topologies"])) for r in csv.DictReader(f)]
assert [n for n, _ in ROWS] == list(range(8))
assert [t for _, t in ROWS[:4]] == [1, 1, 4, 29]
assert all(a <= b for (_, a), (_, b) in zip(ROWS, ROWS[1:]))
assert ROWS[-1][1] == 9535241

ALT = ("A bar chart. The vertical axis is the base-10 logarithm of the count, from 0 to 7. For n from 0 to 7 the "
       "counts are 1, 1, 4, 29, 355, 6942, 209527 and 9535241, each written over its bar. The tops of the bars rise "
       "faster than a straight line.")


@figure("g1-tsp-count", size=(FULL, 2.4), aspect="auto", alt=ALT)
def count(c):
    c.axes(-0.6, 7.6, 0, 7.6, xlabel="n", ylabel=r"\log_{10} T(n)", xticks=range(8), yticks=range(8),
           grid=False, origin=(-0.6, 0), zero="")
    for n, t in ROWS:
        h = math.log10(t)
        if h > 0:
            c.path([(n - 0.3, 0), (n + 0.3, 0), (n + 0.3, h), (n - 0.3, h)], color="accent", width=0.6,
                   closed=True, fill=tint("accent", 0.7))
        else:
            c.segment((n - 0.3, 0), (n + 0.3, 0), color="accent", width=1.2)
        c.label((n, h), f"{t:,}".replace(",", r"\,"), pos="above", size="footnotesize")

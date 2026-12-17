"""N6, Chapter 1, fig:riem-vitali-tiles. The translates V + q of a Vitali set.

A Vitali set V in [0, 1) cannot be drawn; the dust of 40 points frac(k sqrt 2 + 0.05), k = 1, ..., 40, stands in
for it. The rows show V + q for q = -1, -1/2, 0, 1/3, 1/2 and 1, six of the countably many rationals q in [-1, 1].
The rows are disjoint as sets of reals, every point of [0, 1) (the shaded band) lies in some row, and every row
lies in [-1, 2).

The program checks that each row lies in [-1, 2) and that the stand-in dust lies in [0, 1).
"""

import math
from fractions import Fraction

from mhb.figlib import FULL, figure

DUST = [(k * math.sqrt(2) + 0.05) % 1.0 for k in range(1, 41)]
QS = [Fraction(-1), Fraction(-1, 2), Fraction(0), Fraction(1, 3), Fraction(1, 2), Fraction(1)]
NAMES = ["V - 1", r"V - \tfrac12", "V", r"V + \tfrac13", r"V + \tfrac12", "V + 1"]
assert all(0 <= x < 1 for x in DUST)
assert all(-1 <= x + float(q) < 2 for q in QS for x in DUST)
H = 0.32
ALT = ("Six rows of dots above a number line from -1 to 2. Each row is the same dusty pattern of dots, shifted "
       "by -1, -1/2, 0, 1/3, 1/2 and 1. A shaded band marks [0, 1), and a brace under the line marks [-1, 2).")


@figure("n6-riem-vitali-tiles", size=(FULL * 0.85, 2.3), aspect="auto", alt=ALT)
def vitali_tiles(c):
    top = H * (len(QS) + 0.4)
    c.region([(0, -0.05), (1, -0.05), (1, top), (0, top)], color="accent", k=0.88)
    c.number_line(-1, 2, step=0.5, y=0, labels=False, over=0.15)
    for x, t in [(-1, "-1"), (0, "0"), (1, "1"), (2, "2")]:
        c.label((x, 0), t, pos="below", size="footnotesize", gap=3)
    for i, (q, name) in enumerate(zip(QS, NAMES)):
        y = H * (i + 1)
        for x in DUST:
            c.point((x + float(q), y), color="ink", r=1.0)
        c.label((2.1, y), name, pos="right", size="footnotesize")
    c.brace((2, -0.42), (-1, -0.42), r"[-1, 2)", size="footnotesize")
    c.label((0.5, top), r"[0, 1)", pos="above", size="footnotesize", color="accent")

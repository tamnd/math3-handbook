"""T1, Chapter 7, fig:cfr-best-pi. For each q <= 120, the error of the fraction p/q nearest to pi.

The record lows, the fractions closer to pi than all fractions with a smaller denominator, are 3, 13/4, 16/5, 19/6,
22/7, 179/57, 201/64, 223/71, 245/78, 267/85, 289/92, 311/99, 333/106 and 355/113. The convergents 3, 22/7,
333/106 and 355/113 are among them; the others are intermediate fractions. The program finds the records.
"""

import math
from decimal import Decimal
from fractions import Fraction

from mhb.figlib import FULL, figure

X = Fraction(Decimal("3.14159265358979323846264338327950288419716939937510"))
QMAX = 120
NEAR = [None] + [Fraction(round(X * q), q) for q in range(1, QMAX + 1)]
ERR = [None] + [abs(X - NEAR[q]) for q in range(1, QMAX + 1)]
REC, best = [], None
for q in range(1, QMAX + 1):
    if NEAR[q].denominator == q and (best is None or ERR[q] < best):
        best = ERR[q]
        REC.append(q)
assert [str(NEAR[q]) for q in REC] == ["3", "13/4", "16/5", "19/6", "22/7", "179/57", "201/64", "223/71",
                                       "245/78", "267/85", "289/92", "311/99", "333/106", "355/113"]
CONV = {1, 7, 106, 113}
LOG = [None] + [math.log10(float(e)) if e else -8 for e in ERR[1:]]

ALT = ("A scatter plot over q from 1 to 120 of the base-10 logarithm of the distance from pi to the nearest "
       "fraction with denominator q. Most grey dots lie between -2 and -4. Teal dots mark the record lows. Four "
       "orange dots mark the convergents 3, 22/7, 333/106 and 355/113; the last lies far below the rest, near -6.6.")


@figure("t1-cfr-best-pi", size=(FULL, 2.2), aspect="auto", alt=ALT)
def plot(c):
    c.axes(0, QMAX + 2, -7.2, -0.5, xlabel="q", ylabel="", xticks=[20, 40, 60, 80, 100, 120], yticks=[-6, -4, -2],
           yticklabels=["10^{-6}", "10^{-4}", "10^{-2}"], origin=(0, -7.2), over=0.3, zero="")
    for q in range(1, QMAX + 1):
        if q in CONV:
            continue
        c.point((q, LOG[q]), color="series3" if q in REC else "muted", r=1.3 if q in REC else 0.8)
    for q, pos in [(1, "above"), (7, "below"), (106, "above"), (113, "right")]:
        f = NEAR[q]
        lab = "3" if q == 1 else rf"\tfrac{{{f.numerator}}}{{{f.denominator}}}"
        c.point((q, LOG[q]), color="series2", r=1.7, label=lab, pos=pos, size="scriptsize")

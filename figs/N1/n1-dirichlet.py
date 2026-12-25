"""N1, Chapter 5, fig:cont-dirichlet. The Dirichlet function as two dotted lines.

D(x) = 1 for rational x and D(x) = 0 for irrational x, on [0, 1]. A picture can show only finitely many points: the
rationals p/q with q <= 30 on the line y = 1, and the irrational numbers k sqrt(2) - floor(k sqrt(2)) for k = 1 to 120
on the line y = 0. Every interval contains points of both kinds, so near each point the function takes both values 0
and 1. The program checks that the dots on the two lines do not share an x coordinate.
"""

import math
from fractions import Fraction

from mhb.figlib import WIDE, figure

RAT = sorted({Fraction(p, q) for q in range(1, 31) for p in range(0, q + 1)})
IRR = [k * math.sqrt(2) % 1 for k in range(1, 121)]
assert len(RAT) > 60 and min(abs(float(r) - x) for r in RAT for x in IRR) > 0


@figure("n1-dirichlet", size=(WIDE, 1.6), aspect="auto", alt="Many small dots on the line y = 1, with the label x rational, and many small dots on the line y = 0, with the label x irrational, above the interval from 0 to 1.")
def dirichlet(c):
    c.axes(0, 1.05, -0.3, 1.35, xlabel="x", ylabel="y", xticks=[0.5, 1], yticks=[0, 1], origin=(0, -0.3))
    for r in RAT:
        c.point((float(r), 1), color="accent", r=0.6)
    for x in IRR:
        c.point((x, 0), color="accent", r=0.6)
    c.label((0.5, 1.1), r"x \text{ rational}", pos="above", size="footnotesize")
    c.label((0.5, 0.1), r"x \text{ irrational}", pos="above", size="footnotesize")

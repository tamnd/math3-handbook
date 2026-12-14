"""F1, Chapter 4, fig:indexed-intersection. The intervals B_n = (0, 1/n) for n = 1 to 7 have an empty intersection.

Each bar is open at both ends. The dashed line at x = 0.3 meets B_1, B_2 and B_3 but not B_4, since 1/4 < 0.3: each
x > 0 leaves the bars once 1/n <= x. The method: the program finds for x = 3/10 the first n with 1/n <= x and checks
that it is 4, and checks that 0 is in no bar.
"""

from fractions import Fraction

from mhb.figlib import FULL, figure, style

NS = list(range(1, 8))
X = Fraction(3, 10)
first_out = next(n for n in NS if Fraction(1, n) <= X)
assert first_out == 4
assert all(not (0 < 0 < Fraction(1, n)) for n in NS)
W = 4.2
GAP = 0.2

ALT = ("Seven bars above a number line from 0 to 1. The bar of n runs from 0 to 1 over n, open at both ends, so the "
       "bars shrink toward 0. A dashed vertical line at 0.3 crosses the first three bars and misses the rest.")


@figure("f1-indexed-intersection", size=(FULL, 2.0), alt=ALT)
def indexed_intersection(c):
    top = len(NS) * GAP
    for k, n in enumerate(NS):
        y = top - k * GAP
        x1 = W / n
        inside = X < Fraction(1, n)
        col = "ink"
        c.segment((0, y), (x1, y), color=col, width=style.VECTOR)
        c.point((0, y), color=col, hollow=True, r=1.5)
        c.point((x1, y), color=col, hollow=True, r=1.5)
        c.label((-0.06, y), f"B_{{{n}}}", pos="left")
        if inside:
            c.point((float(X) * W, y), color="accent", r=1.6)
    c.segment((float(X) * W, 0.02), (float(X) * W, top + 0.12), color="accent", width=style.CTRL, dash="dashed")
    yl = -0.1
    c.segment((0, yl), (W, yl), color="muted", width=style.AXIS)
    for t, lab in ((0, "0"), (X, "0.3"), (Fraction(1, 2), r"\tfrac12"), (1, "1")):
        c.tick((float(t) * W, yl), length=3)
        c.label((float(t) * W, yl), lab, pos="below")

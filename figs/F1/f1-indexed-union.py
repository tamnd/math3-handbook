"""F1, Chapter 4, fig:indexed-union. The intervals A_n = (1/n, 1] for n = 2 to 8, and their union (0, 1].

Each interval is a bar above the number line with an open end at 1/n and a closed end at 1. The bars grow to the
left and never reach 0. The bottom bar, in the accent, is the union over all n >= 2: it is open at 0. The method: the
program computes the ends 1/n, checks that they decrease toward 0, and checks that each x in (0, 1] lies in A_n for
the first n with 1/n < x.
"""

from fractions import Fraction

from mhb.figlib import FULL, figure, style

NS = list(range(2, 9))
ENDS = [Fraction(1, n) for n in NS]
assert all(ENDS[k + 1] < ENDS[k] for k in range(len(ENDS) - 1))
for x in (Fraction(1, 100), Fraction(3, 10), Fraction(1)):
    n = int(1 / x) + 1
    assert Fraction(1, n) < x <= 1
W = 4.2          # the length of the unit on the page
GAP = 0.2

ALT = ("Seven horizontal bars above a number line from 0 to 1. The bar of n runs from 1 over n, open, to 1, closed; "
       "the bars get longer as n grows. A bar at the bottom runs from 0, open, to 1, closed.")


@figure("f1-indexed-union", size=(FULL, 2.2), alt=ALT)
def indexed_union(c):
    for k, (n, e) in enumerate(zip(NS, ENDS)):
        y = (len(NS) - k) * GAP
        x0 = float(e) * W
        c.segment((x0, y), (W, y), color="ink", width=style.VECTOR)
        c.point((x0, y), color="ink", hollow=True, r=1.5)
        c.point((W, y), color="ink", r=1.5)
        c.label((W + 0.08, y), f"A_{{{n}}}", pos="right")
    y = -0.15
    c.segment((0, y), (W, y), color="accent", width=style.CURVE)
    c.point((0, y), color="accent", hollow=True, r=1.8)
    c.point((W, y), color="accent", r=1.8)
    c.label((W + 0.08, y), r"\textstyle\bigcup_{n} A_n", pos="right", color="accent")
    yl = -0.45
    c.segment((0, yl), (W, yl), color="muted", width=style.AXIS)
    for t, lab in ((0, "0"), (Fraction(1, 4), r"\tfrac14"), (Fraction(1, 2), r"\tfrac12"), (1, "1")):
        c.tick((float(t) * W, yl), length=3)
        c.label((float(t) * W, yl), lab, pos="below")

"""F8 Chapter 13, fig:omin-cubic. The 21 cells of the plane for the curve y^2 = x^3 - x.

The cuts are the zeros -1, 0, 1 of x^3 - x. The program counts the real y at a rational sample point of each column
and checks the numbers 1, 3, 5, 3, 1, 3, 5 of cells.
"""

import math
from fractions import Fraction as Q

from mhb.figlib import FULL, figure


def p(x):
    return x ** 3 - x


SAMPLES = [Q(-3, 2), Q(-1), Q(-1, 2), Q(0), Q(1, 2), Q(1), Q(8, 5)]
COUNT = [1 if p(x) < 0 else 3 if p(x) == 0 else 5 for x in SAMPLES]
assert COUNT == [1, 3, 5, 3, 1, 3, 5] and sum(COUNT) == 21

ALT = ("The curve y squared equals x cubed minus x: an oval between x = -1 and x = 0 and a branch that opens to the "
       "right from x = 1. Dashed vertical lines pass through the marked points (-1, 0), (0, 0) and (1, 0). Below "
       "the picture stand the numbers 1, 3, 5, 3, 1, 3, 5.")


@figure("f8-omin-cubic", size=(FULL * 0.8, 2.9), aspect="auto", alt=ALT)
def cubic(c):
    base = -2.35
    for x in (-1, 0, 1):
        c.segment((x, base), (x, 2.2), color="muted", width=0.6, dash="dashed")
    n = 80
    for s in (1, -1):
        oval = [(-0.5 - 0.5 * math.cos(math.pi * k / n), 0) for k in range(n + 1)]
        c.curve([(x, s * math.sqrt(max(p(x), 0))) for x, _ in oval], color="accent", width=1.4)
        right = [1 + 0.82 * (k / n) ** 2 for k in range(n + 1)]
        c.curve([(x, s * math.sqrt(max(p(x), 0))) for x in right], color="accent", width=1.4)
    for x in (-1, 0, 1):
        c.point((x, 0), r=2.4)
    c.arrow((-2.0, base), (2.25, base), width=0.5)
    c.label((2.25, base), "x", pos="right", size="footnotesize", gap=3)
    for x in (-1, 0, 1):
        c.tick((x, base))
        c.label((x, base), str(x), pos="below", size="footnotesize", gap=5)
    for x, k in zip((-1.5, -1, -0.5, 0, 0.5, 1, 1.6), COUNT):
        c.label((x, -3.15), str(k), pos="center", size="small", color="accent")

"""N13, Chapter 10, fig:hos-lattice-error. The error N(R) - pi R^2 of the circle problem for the integers R from 1 to 1000.

The program counts the points column by column. It checks the counts of the table for R = 10, 100 and 1000, and the largest quotient
2.60 of the error and R^(2/3) at R = 72.
"""

import math

from mhb.figlib import FULL, figure


def count(r):
    return sum((2 if x else 1) * (2 * math.isqrt(r * r - x * x) + 1) for x in range(r + 1))


assert [count(r) for r in (10, 100, 1000)] == [317, 31417, 3141549]
ERR = [(r, count(r) - math.pi * r * r) for r in range(1, 1001)]
QUOT = max(ERR, key=lambda p: abs(p[1]) / p[0] ** (2 / 3))
assert QUOT[0] == 72 and f"{abs(QUOT[1]) / 72 ** (2 / 3):.2f}" == "2.60"
MAX = max(abs(e) for r, e in ERR)

ALT = ("A cloud of 1000 points over R from 1 to 1000, above and below the horizontal axis. It becomes wider with R. Two dashed curves, "
       "which are at the heights 100 and -100 for R = 1000, contain many of the points, and some points are outside.")


@figure("n13-hos-lattice-error", size=(FULL * 0.9, 2.5), aspect="auto", alt=ALT)
def error(c):
    top = 10 * math.ceil(MAX / 10)
    print("largest error", MAX, "inside", sum(abs(e) <= r ** (2 / 3) for r, e in ERR))
    c.axes(0, 1000, -top, top, xlabel="R", ylabel="", xticks=[500, 1000], yticks=[-100, 100], zero="", over=0.04 * top)
    for r, e in ERR:
        c.point((r, e), color="accent", r=0.55)
    for sign in (1, -1):
        c.path([(r, sign * r ** (2 / 3)) for r in range(0, 1001, 10)], color="ink", width=1.0, dash="dashed")

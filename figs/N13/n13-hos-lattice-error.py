"""N13, Chapter 10, fig:hos-lattice-error. The error N(R) - pi R^2 of the circle problem for the integers R from 1 to 1000.

The program counts the points column by column. It checks the counts of the table for R = 10, 100 and 1000, and the largest quotient
2.60 of the error and R^(2/3) at R = 72, and that 981 of the errors are negative.
"""

import math

from mhb.figlib import FULL, figure


def count(r):
    return sum((2 if x else 1) * (2 * math.isqrt(r * r - x * x) + 1) for x in range(r + 1))


assert [count(r) for r in (10, 100, 1000)] == [317, 31417, 3141549]
ERR = [(r, count(r) - math.pi * r * r) for r in range(1, 1001)]
QUOT = max(ERR, key=lambda p: abs(p[1]) / p[0] ** (2 / 3))
assert QUOT[0] == 72 and f"{abs(QUOT[1]) / 72 ** (2 / 3):.2f}" == "2.60"
assert sum(e < 0 for r, e in ERR) == 981 and -205 < min(e for r, e in ERR) and max(e for r, e in ERR) < 20

ALT = ("A cloud of 1000 points over R from 1 to 1000. Almost all of them are below the horizontal axis, and the cloud becomes wider with "
       "R. Two dashed curves reach the heights 100 and -100 at R = 1000. Many of the points are between them, and many are below the lower "
       "curve.")


@figure("n13-hos-lattice-error", size=(FULL * 0.9, 2.5), aspect="auto", alt=ALT)
def error(c):
    c.axes(0, 1060, -210, 120, xlabel="R", ylabel="", xticks=[500, 1000], yticks=[-200, -100, 100], zero="", halo=("x500", "x1000"),
           over=10)
    for r, e in ERR:
        c.point((r, e), color="accent", r=0.55)
    for sign in (1, -1):
        c.path([(r, sign * r ** (2 / 3)) for r in range(0, 1001, 10)], color="ink", width=1.0, dash="dashed")

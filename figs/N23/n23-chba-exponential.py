"""N23, Chapter 12, fig:chba-exponential. The errors of Taylor's polynomial and of the best polynomial of degree 2 for exp(x).

The program checks that the error of the best polynomial takes the values +-0.0450174 with alternate signs at four points and that no
value on a fine grid is larger.
"""

import math

from mhb.figlib import WIDE, figure

C = (0.9890396950, 1.1301836384, 0.5540411231)
D = 0.0450174
XS = [-1, -0.436958, 0.560058, 1]


def best(x):
    return math.exp(x) - (C[0] + x * (C[1] + x * C[2]))


def taylor(x):
    return math.exp(x) - (1 + x + x * x / 2)


for _i, _x in enumerate(XS):
    assert abs(best(_x) - (-1) ** (_i + 1) * D) < 2e-6
assert max(abs(best(-1 + k / 1000)) for k in range(2001)) < D + 2e-6
assert abs(taylor(1) - 0.2182818) < 1e-6 and abs(taylor(-1) + 0.1321206) < 1e-6

ALT = ("Two error curves over x from minus 1 to 1. The dashed curve is near 0 around x = 0, goes down to about minus 0.13 at the "
       "left end and up to about 0.22 at the right end. The solid curve swings between two level lines at plus and minus 0.045. "
       "It meets them at four dots, first the lower line, then the upper one, the lower one and the upper one.")


@figure("n23-chba-exponential", size=(WIDE, 2.4), aspect="auto", alt=ALT)
def exponential(c):
    c.axes(-1.08, 1.02, -0.15, 0.23, xlabel="x", ylabel="", xticks=[-1, -0.5, 0, 0.5, 1], yticks=[-0.1, 0, 0.1, 0.2],
           over=0.03, zero="", origin=(-1.08, -0.15))
    c.segment((-1.08, 0), (1.02, 0), color="muted", width=0.4)
    for s in (-1, 1):
        c.segment((-1, s * D), (1, s * D), color="muted", width=0.4)
    c.function(taylor, -1, 1, n=200, color="series2", width=1.0, dash="dashed")
    c.function(best, -1, 1, n=300, color="series1", width=1.3)
    for x in XS:
        c.point((x, best(x)), color="series1", r=1.9)

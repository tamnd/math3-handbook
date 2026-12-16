"""G1, Chapter 1, fig:tsp-neighbourhoods. A neighbourhood of a point, and a set that is not a neighbourhood of a point
on its edge.

Left: a set N, the region inside the curve rho = 1.25 + 0.25 sin 2t + 0.1 cos 5t, with its edge; a point x and an
open disc U about x inside N, so N is a neighbourhood of x. Right: the closed square S = [0, 2] x [0, 1.6] and the point
x = (2, 0.8) on its right edge; every disc about x has points to the right of x, outside S, so S is not a neighbourhood
of x. The program checks that the disc U lies inside N, with a margin, and that the drawn disc about the edge point
has points outside S.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure


def rho(t):
    return 1.25 + 0.25 * math.sin(2 * t) + 0.1 * math.cos(5 * t)


TS = np.linspace(0, 2 * math.pi, 241)
N = [(rho(t) * math.cos(t), rho(t) * math.sin(t)) for t in TS]
X, R = (0.25, 0.1), 0.5
assert min(rho(t) for t in TS) > math.hypot(*X) + R + 0.1
SQ = [(0, 0), (2, 0), (2, 1.6), (0, 1.6)]
Y, RY = (2.0, 0.8), 0.35
assert Y[0] + RY > 2

ALT = ("Two panels. Left: a rounded blob N with a solid edge. Inside it a point x and a dashed circle U around x that "
       "stays inside N. Right: a square S with a point x on its right edge. A dashed circle around x reaches out of the "
       "square on the right, and that part of the disc is not shaded.")


@figure("g1-tsp-neighbourhoods", size=(FULL, 1.9), panels=2, share=False, alt=ALT)
def neighbourhoods(a, b):
    a.region(N)
    a.path(N, color="accent", width=1.0, closed=True)
    a.circle(X, R, color="ink", width=0.8, dash="dashed")
    a.point(X, "x", pos="below")
    a.label((X[0] + R * 0.7, X[1] + R * 0.7), "U", pos="above right")
    a.label(N[30], "N", pos="above right", color="accent")
    a.caption = r"$N$ is a neighbourhood of $x$"
    b.view(-0.6, 3.0, -0.3, 1.9)
    b.region(SQ)
    b.path(SQ, color="accent", width=1.0, closed=True)
    b.circle(Y, RY, color="ink", width=0.8, dash="dashed")
    b.point(Y, "x", pos="left")
    b.label((0.25, 1.35), "S", color="accent")
    b.caption = r"$S$ is not a neighbourhood of $x$"

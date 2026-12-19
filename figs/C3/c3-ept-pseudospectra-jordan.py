"""C3, Chapter 6, fig:ept-pseudospectra-jordan. The Jordan block J of order 16 with eigenvalue 0. Its
eps-pseudospectra are discs about 0, since D J D^{-1} = e^{-i phi} J for the unitary D = diag(e^{i k phi}). The
program finds the radii by bisection: 0.799, 0.577, 0.427 and 0.318 for eps = 10^{-2}, 10^{-4}, 10^{-6} and 10^{-8},
each above eps^{1/16}. It checks them against the contours of log10 sigma_min(z I - J) on a grid of 61 by 61 points
over [-1.1, 1.1]^2, which stay within 0.02 of the circles, and checks that the radius for eps = 10^{-16} is 0.10006,
the circle of fig:ept-opening."""

import math

import numpy as np

from _ept import jordan, pseudo_lines, radius
from mhb.figlib import WIDE, figure

N = 16
LEVELS = (-2, -4, -6, -8)
RAD = {e: radius(N, 10.0 ** e) for e in LEVELS}
assert [round(RAD[e], 3) for e in LEVELS] == [0.799, 0.577, 0.427, 0.318]
assert all(RAD[e] > 10 ** (e / N) for e in LEVELS)
assert abs(radius(N, 1e-16) - 0.10006) < 5e-6
XS = np.linspace(-1.1, 1.1, 61)
LINES, _ = pseudo_lines(jordan(N), XS, XS, LEVELS)
for e in LEVELS:
    assert max(abs(math.hypot(*p) - RAD[e]) for line in LINES[e] for p in line) < 0.02

ALT = ("The complex plane from -1.1 to 1.1 in both directions, with the eigenvalue 0 as a black dot. Four "
       "concentric circles about 0, of radii 0.32, 0.43, 0.58 and 0.80, are the boundaries of the pseudospectra "
       "for eps = 10^{-8}, 10^{-6}, 10^{-4} and 10^{-2}, each labelled just outside it on the lower right. A dotted circle of radius "
       "0.1 lies inside them.")


@figure("c3-ept-pseudospectra-jordan", size=(WIDE, 2.4), alt=ALT)
def pseudospectra_jordan(c):
    c.axes(-1.1, 1.1, -1.05, 1.05, xlabel=r"\operatorname{Re}", ylabel=r"\operatorname{Im}", xticks=[-1, 1],
           yticks=[-1, 1], origin=(0, 0), zero="", grid=False, over=0.15)
    for e, col in zip(LEVELS, ("ink", "accent", "muted", "accent")):
        c.circle((0, 0), RAD[e], color=col, width=0.7)
    t = math.radians(-50)
    for e, r in zip(LEVELS, (0.88, (RAD[-2] + RAD[-4]) / 2, (RAD[-4] + RAD[-6]) / 2, (RAD[-6] + RAD[-8]) / 2)):
        c.label((r * math.cos(t), r * math.sin(t)), r"10^{%d}" % e, pos="center", size="scriptsize")
    c.circle((0, 0), 0.1, color="muted", width=0.5, dash="dotted")
    c.point((0, 0), r=1.1, color="ink")

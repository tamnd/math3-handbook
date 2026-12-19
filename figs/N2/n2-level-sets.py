"""N2, Chapter 2, fig:top-level-sets.

Level curves x^2 - y^2 = c for c = -2, -1, 0, 1, 2 in the square [-2.4, 2.4]^2. For c > 0 they are hyperbolas that
open left and right, for c < 0 hyperbolas that open up and down, and for c = 0 the two lines y = x and y = -x.

The method: each curve is a parametrization (for c > 0, x = +-sqrt(c + y^2)); the program checks that each drawn
point satisfies x^2 - y^2 = c.
"""

import math

import numpy as np

from mhb.figlib import figure

W = 2.4
S = np.linspace(-W, W, 121)
CURVES = {}
for cv in (-2, -1, 1, 2):
    branches = []
    for s in (1, -1):
        if cv > 0:
            pts = [(s * math.sqrt(cv + y * y), y) for y in S]
        else:
            pts = [(x, s * math.sqrt(-cv + x * x)) for x in S]
        branches.append([p for p in pts if abs(p[0]) <= W and abs(p[1]) <= W])
    CURVES[cv] = branches
for cv, branches in CURVES.items():
    for b in branches:
        assert all(abs(x * x - y * y - cv) < 1e-9 for x, y in b)
ALT = ("Axes x and y from -2.4 to 2.4. The two diagonal lines y = x and y = -x cross at the origin and are labelled "
       "0. Between them on the left and right lie two pairs of hyperbola branches, labelled 1 and 2, with vertices "
       "at x = 1 and x = 1.41. Above and below lie two pairs of branches labelled -1 and -2, with vertices at y = 1 "
       "and y = 1.41.")


@figure("n2-level-sets", size=(2.6, 2.6), alt=ALT)
def level_sets(c):
    c.view(-W - 0.1, W + 0.1, -W - 0.1, W + 0.1)
    c.arrow((-W, 0), (W, 0), color="muted", width=0.5)
    c.arrow((0, -W), (0, W), color="muted", width=0.5)
    c.label((W, 0), "x", pos="below left")
    c.label((0, W), "y", pos="below left")
    for cv, branches in CURVES.items():
        col = "accent" if cv > 0 else "ink"
        for b in branches:
            c.path(b, color=col, width=1.0)
    c.segment((-W, -W), (W, W), color="muted", width=1.0, dash="dashed")
    c.segment((-W, W), (W, -W), color="muted", width=1.0, dash="dashed")
    c.label((1, 0), "1", pos="below right", color="accent", size="small")
    c.label((math.sqrt(2), 0), "2", pos="above right", color="accent", size="small")
    c.label((0, 1), "-1", pos="below left", size="small")
    c.label((0, math.sqrt(2)), "-2", pos="above left", size="small")
    c.label((W - 0.3, W - 0.3), "0", pos="left", color="muted", size="small", halo=True)

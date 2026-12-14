"""A1, Chapter 12, fig:conic-classification. Which curve a x^2 + 2xy + c y^2 = 1 is, read from the point (a, c).

The matrix is S = [[a, 1], [1, c]] with det S = ac - 1. Above the branch ac = 1 with a > 0 both eigenvalues are
positive: an ellipse. Below the other branch (a < 0) both are negative: no points at all. Between the branches
(ac < 1) the eigenvalues have opposite signs: a hyperbola. On the branches one eigenvalue is 0: two parallel lines
(a > 0) or nothing (a < 0). The method: the program samples (a, c) on a grid and checks the signs of the eigenvalues
of S in each region against the rule; the region is drawn from the branch c = 1/a.
"""

import numpy as np

from mhb.figlib import WIDE, figure

R = 3.2
rng = np.random.default_rng(1212)
for a, c in rng.uniform(-R, R, (400, 2)):
    lam = np.linalg.eigvalsh(np.array([[a, 1], [1, c]]))
    if abs(a * c - 1) < 1e-6:
        continue
    if a * c > 1 and a > 0:
        assert lam.min() > 0
    elif a * c > 1:
        assert lam.max() < 0
    else:
        assert lam.min() < 0 < lam.max()
A0 = 1 / R
BR = [(t, 1 / t) for t in np.geomspace(A0, R, 120)]
ALT = ("The (a, c) plane with the hyperbola ac = 1. The region above its right branch is shaded and marked ellipses; "
       "the region below its left branch is marked no points; the rest is marked hyperbolas.")


@figure("a1-conic-classification", size=(WIDE, 3.0), alt=ALT)
def conics(c):
    c.view(-R, R + 0.2, -R, R + 0.2)
    c.region(BR + [(R, R)], k=0.8)
    c.region([(-x, -y) for x, y in BR] + [(-R, -R)], color="muted", k=0.85)
    c.axes(-R, R, -R, R, xlabel="a", ylabel="c", xticks=(-3, -2, -1, 1, 2, 3), yticks=(-3, -2, -1, 1, 2, 3))
    c.curve(BR)
    c.curve([(-x, -y) for x, y in BR])
    c.text((2.1, 2.3), "ellipses")
    c.text((-2.0, -2.3), "no points")
    c.text((1.9, -1.9), "hyperbolas")
    c.text((-1.9, 1.9), "hyperbolas")
    c.point((2, 2), "(2, 2)", pos="below left")
    c.point((1, 1), "(1, 1)", pos="below right")
    c.label((2.2, 1 / 2.2), "ac = 1", pos="above right", color="accent")

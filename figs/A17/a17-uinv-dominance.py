"""A17, Chapter 5, fig:uinv-dominance. The lists x in R^2 with Phi(x) <= Phi(2, 1) for every symmetric gauge
function Phi: the octagon where both Ky Fan conditions max |x_i| <= 2 and |x_1| + |x_2| <= 3 hold. With it the level
sets through (2, 1) of Phi_infinity, Phi_1, Phi_2 and Phi_4.

The method: the program checks that each corner of the octagon satisfies both Ky Fan conditions with equality, that
the eight corners lie on or inside the levels of Phi_2 and Phi_4 through (2, 1), that all four curves pass through
(2, 1), and, on a grid of 161 x 161 points, that a point satisfies the two Ky Fan conditions exactly when it lies in
the octagon (by a test against its eight edges).
"""

import numpy as np

from mhb.figlib import FULL, figure

Y = np.array([2.0, 1.0])


def phi(p, x):
    x = np.abs(np.asarray(x, float))
    return np.max(x, axis=-1) if p == np.inf else np.sum(x ** p, axis=-1) ** (1 / p)


OCT = np.array([(2, 1), (1, 2), (-1, 2), (-2, 1), (-2, -1), (-1, -2), (1, -2), (2, -1)], float)
assert np.allclose(phi(np.inf, OCT), 2) and np.allclose(phi(1.0, OCT), 3)
for p in (2.0, 4.0):
    assert np.all(phi(p, OCT) <= phi(p, Y) + 1e-12)

# The octagon is convex and its corners go counterclockwise; a point is inside when it is left of every edge.
G = np.linspace(-2.4, 2.4, 161)
XX, YY = np.meshgrid(G, G)
P = np.c_[XX.ravel(), YY.ravel()]
inside = np.ones(len(P), bool)
for a, b in zip(OCT, np.roll(OCT, -1, axis=0)):
    inside &= (b[0] - a[0]) * (P[:, 1] - a[1]) - (b[1] - a[1]) * (P[:, 0] - a[0]) >= -1e-9
kyfan = (phi(np.inf, P) <= 2 + 1e-9) & (phi(1.0, P) <= 3 + 1e-9)
assert np.array_equal(inside, kyfan)

ANG = np.linspace(0, 2 * np.pi, 721)
DIRS = np.c_[np.cos(ANG), np.sin(ANG)]
PS = [np.inf, 1.0, 2.0, 4.0]
LEVELS = {}
for p in PS:
    pts = DIRS * (phi(p, Y) / phi(p, DIRS))[:, None]
    assert np.allclose(phi(p, pts), phi(p, Y))
    LEVELS[p] = pts

ALT = ("A shaded octagon centered at the origin with corners (2, 1), (1, 2), (-1, 2) and so on. Around it four closed "
       "curves: a square with sides at x = 2 and y = 2 and their negatives, a square turned by 45 degrees with corners "
       "at (3, 0) and (0, 3) and the like, a circle of radius about 2.24, and a rounded square between them. All four "
       "curves pass through the black dot at (2, 1). A legend on the right names the curves.")

NAMES = [r"\Phi_\infty", r"\Phi_1", r"\Phi_2", r"\Phi_4"]
STYLE = [("series1", "solid"), ("series3", "dotted"), ("series2", "dashed"), ("series5", "densely dashed")]


@figure("a17-uinv-dominance", size=(FULL, 3.0), alt=ALT)
def dominance(cv):
    cv.region(OCT, color="muted", k=0.75, edge="ink")
    cv.segment((-3.3, 0), (3.3, 0), color="muted", width=0.4)
    cv.segment((0, -3.3), (0, 3.3), color="muted", width=0.4)
    for i, p in enumerate(PS):
        color, dash = STYLE[i]
        cv.curve(LEVELS[p], color=color, dash=dash, closed=True)
        y = 1.8 - 0.8 * i
        cv.segment((4.0, y), (4.7, y), color=color, dash=dash, width=1.2)
        cv.label((4.7, y), NAMES[i], pos="right", color=color, size="footnotesize")
    cv.point(Y, color="ink", r=2.2)
    cv.label(Y, "(2, 1)", pos="left", size="footnotesize")

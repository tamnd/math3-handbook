"""A17, Chapter 5, fig:uinv-gauges. The unit balls of the gauge functions Phi_1, Phi_{3/2}, Phi_2, Phi_4 and
Phi_infinity in the plane, with the four lines of symmetry.

The method: for 721 directions u the program puts the boundary point u / Phi_p(u), checks that Phi_p is 1 there,
that Phi_infinity <= Phi_p <= Phi_1 at each point (so each ball lies between the two squares), and that the set of
points is unchanged by the swap of the coordinates and by the change of sign of one coordinate.
"""

import numpy as np

from mhb.figlib import FULL, figure

PS = [1.0, 1.5, 2.0, 4.0, np.inf]


def phi(p, x):
    x = np.abs(np.asarray(x, float))
    return np.max(x, axis=-1) if p == np.inf else np.sum(x ** p, axis=-1) ** (1 / p)


ANG = np.linspace(0, 2 * np.pi, 721)
DIRS = np.c_[np.cos(ANG), np.sin(ANG)]
BALLS = {}
for p in PS:
    pts = DIRS / phi(p, DIRS)[:, None]
    assert np.allclose(phi(p, pts), 1)
    assert np.all(phi(np.inf, pts) <= 1 + 1e-12) and np.all(phi(1.0, pts) >= 1 - 1e-12)
    for img in (pts[:, ::-1], pts * [-1, 1], pts * [1, -1]):
        assert np.allclose(phi(p, img), 1)
    BALLS[p] = pts

ALT = ("Five closed curves around the origin in the plane, all through the points (1, 0), (0, 1), (-1, 0) and "
       "(0, -1). The innermost is a square with corners on the axes, the outermost a square with sides parallel to "
       "the axes and corners at (1, 1) and the like. Between them lie, from inside out, a rounded diamond, the unit "
       "circle and a rounded square. Dashed grey lines show the two axes and the two diagonals. A legend on the right "
       "names the five curves.")

NAMES = [r"\Phi_1", r"\Phi_{3/2}", r"\Phi_2", r"\Phi_4", r"\Phi_\infty"]
STYLE = [("series3", "dotted"), ("series4", "dash dot"), ("series2", "dashed"), ("series5", "densely dashed"),
         ("series1", "solid")]


@figure("a17-uinv-gauges", size=(FULL, 2.9), alt=ALT)
def gauges(cv):
    for d in [(1, 0), (0, 1), (1, 1), (1, -1)]:
        d = 1.3 * np.array(d, float) / max(abs(d[0]), abs(d[1]))
        cv.segment(-d, d, color="muted", width=0.4, dash="dashed")
    for i, p in enumerate(PS):
        color, dash = STYLE[i]
        cv.curve(BALLS[p], color=color, dash=dash, closed=True)
        y = 0.9 - 0.45 * i
        cv.segment((1.9, y), (2.3, y), color=color, dash=dash, width=1.2)
        cv.label((2.3, y), NAMES[i], pos="right", color=color, size="footnotesize")
    cv.label((1, 0), "1", pos="below right", size="footnotesize")
    cv.label((0, 1), "1", pos="above left", size="footnotesize")

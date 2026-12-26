"""G4, Chapter 11, fig:frb-opening.

Two panels in space. (a) The horizontal planes dz = 0 at the points of a grid, with the levels z = 0 and z = 1
drawn as faint surfaces. (b) The planes ker(dz - y dx) at the same points: each is spanned by (1, 0, y) and
(0, 1, 0), so it contains the direction of d/dy and has the slope y in the direction of x.

The program checks that the two spanning vectors of each plane are killed by the form dz - y dx, and that the
planes of (b) at y = 0 are the horizontal ones.
"""

import numpy as np

from g4kit import Scene, patch
from mhb.figlib import FULL, figure

XS = (-1.0, 0.0, 1.0)
YS = (-1.0, 0.0, 1.0)
ZS = (0.0, 1.0)
R = 0.22


def theta(p, v):
    """The form dz - y dx at p applied to v."""
    return v[2] - p[1] * v[0]


def frame(p):
    e1 = np.array([1.0, 0.0, p[1]])
    return e1 / np.linalg.norm(e1), np.array([0.0, 1.0, 0.0])


POINTS = [np.array([x, y, z]) for x in XS for y in YS for z in ZS]
for p in POINTS:
    e1, e2 = frame(p)
    assert abs(theta(p, e1)) < 1e-12 and abs(theta(p, e2)) < 1e-12
    if p[1] == 0:
        assert np.allclose(e1, (1, 0, 0))
ALT = ("Two panels of small square tiles at the points of a grid in space. On the left, every tile is horizontal, "
       "and the tiles at each height lie in a faint horizontal sheet. On the right, the tiles are flat in the middle "
       "row, y = 0, and tilt about lines parallel to the y-axis in the rows on both sides, in opposite directions, "
       "and no sheet fits them.")


def axes(s, o=(-1.6, -1.6, -0.3), L=0.6):
    o = np.asarray(o, float)
    for k, name in enumerate("xyz"):
        e = np.zeros(3)
        e[k] = L
        s.arrow(o, o + e, color="muted", width=0.5)
        s.ax.label(o + 1.15 * e, name, pos="center", color="muted", size="footnotesize")


@figure("g4-frb-opening", size=(FULL, 2.4), panels=2, view=(-55, 22), share=False, alt=ALT)
def opening(a, b):
    s = Scene(a)
    axes(s)
    for z in ZS:
        s.surface(patch((0, 0, z), (1, 0, 0), (0, 1, 0), 1.4, n=1), color="muted", edge="light", width=0.2,
                  k=(0.9, 0.95), opacity=0.5)
    for p in POINTS:
        s.surface(patch(p + (0, 0, 0.01), (1, 0, 0), (0, 1, 0), R, n=1), color="series1", edge="series1",
                  width=0.4, k=(0.55, 0.7))
    s.draw()
    s = Scene(b)
    axes(s)
    for p in POINTS:
        e1, e2 = frame(p)
        s.surface(patch(p, e1, e2, R, n=1), color="series2", edge="series2", width=0.4, k=(0.5, 0.75))
    s.draw()
    a.text(np.array([0.0, 0.6, 2.0]), r"$dz = 0$", pos="center", size="footnotesize")
    b.text(np.array([0.0, 0.6, 2.0]), r"$dz - y\,dx = 0$", pos="center", size="footnotesize")

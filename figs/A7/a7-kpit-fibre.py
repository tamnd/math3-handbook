"""A7, Chapter 7, fig:kpit-fibre. The map (x, u) -> (x, xu) from the (x, u)-plane to the (x, y)-plane.

The horizontal line u = c goes onto the line y = cx through the origin, and the whole line x = 0 goes to the
origin. So the fibre over the origin is a line, of dimension 1, while the
fibre over a point with x != 0 is one point. The program checks these facts on sample points.
"""

import numpy as np

from mhb.figlib import WIDE, figure


def phi(x, u):
    return (x, x * u)


SLOPES = [-1.0, -0.5, 0.0, 0.5, 1.0]
R = 1.2
for c0 in SLOPES:
    for x in np.linspace(-R, R, 9):
        X, Y = phi(x, c0)
        assert abs(Y - c0 * X) < 1e-12
for u in np.linspace(-R, R, 9):
    assert phi(0.0, u) == (0.0, 0.0)
for x in (-1.0, 0.5):   # off x = 0 the fibre is one point: u = y / x
    X, Y = phi(x, 0.7)
    assert abs(Y / X - 0.7) < 1e-12

ALT = ("Two panels. On the left, the (x, u)-plane with five horizontal lines and the vertical line x = 0 drawn "
       "thick. On the right, the (x, y)-plane with five lines through the origin and a dot at the origin.")


def axes(c, ylab):
    c.arrow((-R - 0.15, 0), (R + 0.25, 0), color="muted")
    c.arrow((0, -R - 0.15), (0, R + 0.25), color="muted")
    c.label((R + 0.25, 0), "x", pos="right", size="footnotesize")
    c.label((0, R + 0.25), ylab, pos="above", size="footnotesize")


@figure("a7-kpit-fibre", size=(WIDE * 0.75, 2.2), panels=2, alt=ALT)
def fibre(left, right):
    axes(left, "u")
    for c0 in SLOPES:
        left.segment((-R, c0), (R, c0), color="ink", width=0.7)
    left.segment((0, -R), (0, R), color="accent", width=2.0)
    left.label((0, -R), "x = 0", pos="below right", size="footnotesize", color="accent")
    axes(right, "y")
    for c0 in SLOPES:
        t = R / max(1.0, abs(c0))
        right.segment(phi(-t, c0), phi(t, c0), color="ink", width=0.7)
    right.point((0, 0), color="accent", r=2.4)

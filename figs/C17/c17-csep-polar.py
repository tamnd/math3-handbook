"""C17, Chapter 1, fig:csep-polar. A set of three points, its polar and its bipolar.

A = {p_1, p_2, p_3} with p_1 = (1.5, 0.5), p_2 = (0.5, 1.5), p_3 = (-1, 0.5). The polar A° is the set of the y with
<p_i, y> <= 1 for i = 1, 2, 3; it is unbounded, since 0 is not inside the convex hull of A. The bipolar is the convex
hull of A and 0, by the bipolar theorem. The program clips A° to the window, checks its corners against the three
inequalities, finds the two corners of A° itself, and checks <x, y> <= 1 for the corners x of the hull of A and 0
and these corners y.
"""

import itertools

import numpy as np

from mhb.figlib import FULL, figure

P = np.array([[1.5, 0.5], [0.5, 1.5], [-1.0, 0.5]])
HULL = [(0.0, 0.0), (1.5, 0.5), (0.5, 1.5), (-1.0, 0.5)]   # conv(A and 0), counterclockwise
W = (-2.2, 1.6, -2.2, 1.3)                                  # the window of the right panel


def clip(poly, a, b):
    """The part of the polygon where <a, x> <= b (Sutherland-Hodgman)."""
    out = []
    for i in range(len(poly)):
        u, v = np.array(poly[i]), np.array(poly[(i + 1) % len(poly)])
        fu, fv = a @ u - b, a @ v - b
        if fu <= 0:
            out.append(tuple(u))
        if fu * fv < 0:
            out.append(tuple(u + fu / (fu - fv) * (v - u)))
    return out


box = [(W[0], W[2]), (W[1], W[2]), (W[1], W[3]), (W[0], W[3])]
POLAR = box
for p in P:
    POLAR = clip(POLAR, p, 1.0)
for y in POLAR:
    assert all(p @ np.array(y) <= 1 + 1e-12 for p in P)
# the true corners of A°: where two of the lines <p_i, y> = 1 meet inside the polar
CORNERS = []
for i, j in itertools.combinations(range(3), 2):
    y = np.linalg.solve(P[[i, j]], np.ones(2))
    if all(p @ y <= 1 + 1e-12 for p in P):
        CORNERS.append(y)
assert len(CORNERS) == 2
# each corner of conv(A and 0) satisfies <x, y> <= 1 at the corners of A°
for x in HULL:
    for y in CORNERS:
        assert np.array(x) @ y <= 1 + 1e-12
ALT = ("Two panels at one scale. Left: three marked points p_1, p_2, p_3 and the origin, with the shaded "
       "quadrilateral of their convex hull, which is the bipolar. Right: the polar of the three points, a shaded "
       "region bounded by three lines, one for each point; it contains the origin on its inside, widens "
       "downwards and runs off the bottom of the picture.")


@figure("c17-csep-polar", size=(FULL, 2.3), panels=2, alt=ALT)
def polar(left, right):
    left.view(-1.6, 2.0, -0.6, 2.0)
    left.region(HULL, color="accent", edge="accent")
    for p in P:
        left.point(tuple(p), r=1.7)
    left.label(tuple(P[0]), "p_1", pos="right", gap=3)
    left.label(tuple(P[1]), "p_2", pos="above", gap=3)
    left.label(tuple(P[2]), "p_3", pos="left", gap=3)
    left.point((0, 0), r=1.4, hollow=True)
    left.label((0, 0), "0", pos="below", gap=3)
    left.caption = r"$A$ and $A^{\circ\circ}$"
    right.view(*W)
    right.region(POLAR, color="accent", edge=None)
    for p in P:
        a, b = p
        if abs(b) > 1e-12:
            right.line((W[0], (1 - a * W[0]) / b), (W[1], (1 - a * W[1]) / b), color="ink", width=0.6)
    right.segment((W[0], 0), (W[1], 0), color="muted", width=0.4)
    right.segment((0, W[2]), (0, W[3]), color="muted", width=0.4)
    for y in CORNERS:
        right.point(tuple(y), r=1.4)
    right.label((-0.9, -1.5), r"A^{\circ}", pos="center", halo=True)
    right.caption = r"$A^{\circ}$"

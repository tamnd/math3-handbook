"""G26, Chapter 2, fig:cbod-reuleaux. The Reuleaux triangle of width 1 between two parallel lines.

The Reuleaux triangle is bounded by three arcs of radius 1 about the corners of an equilateral triangle with side 1.
It is drawn turned by 0, 20 and 45 degrees and moved up so that its lowest point is on the line y = 0. The program
checks that its highest point is then on the line y = 1, so that the width in the vertical direction is 1 in each
position, and that the area is (pi - sqrt 3)/2.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

S3 = math.sqrt(3)
P = np.array([[0.0, 0.0], [1.0, 0.0], [0.5, S3 / 2]])


def boundary(n=60):
    """The boundary of the Reuleaux triangle: for each corner the arc about it between the two other corners."""
    pts = []
    for j in range(3):
        a, b = P[(j + 1) % 3] - P[j], P[(j + 2) % 3] - P[j]
        t0, t1 = math.atan2(a[1], a[0]), math.atan2(b[1], b[0])
        if t1 < t0:
            t1 += 2 * math.pi
        for t in np.linspace(t0, t1, n):
            pts.append(P[j] + np.array([math.cos(t), math.sin(t)]))
    return np.array(pts)


def turned(deg):
    c = P.mean(axis=0)
    r = math.radians(deg)
    M = np.array([[math.cos(r), -math.sin(r)], [math.sin(r), math.cos(r)]])
    pts = (boundary() - c) @ M.T
    corners = (P - c) @ M.T
    lo = pts[:, 1].min()
    return pts - [0, lo], corners - [0, lo]


B0 = boundary(4000)
x, y = B0[:, 0], B0[:, 1]
AREA = 0.5 * abs(np.dot(x, np.roll(y, -1)) - np.dot(y, np.roll(x, -1)))
assert abs(AREA - (math.pi - S3) / 2) < 1e-5 and abs(AREA - 0.7048) < 1e-4
for deg in (0, 20, 45):
    pts, _ = turned(deg)
    assert np.allclose(pts[:, 1].max(), 1.0, atol=1e-3)

ALT = ("Three copies of a Reuleaux triangle, a curved triangle bounded by three circular arcs, side by side. They are "
       "turned by 0, 20 and 45 degrees. Each copy lies between the horizontal lines y = 0 and y = 1 and touches both "
       "lines, one of them at a corner and the other on an arc.")


@figure("g26-cbod-reuleaux", size=(FULL, 1.6), alt=ALT)
def reuleaux(c):
    shifts = (0.0, 1.45, 2.9)
    c.segment((-0.35, 0), (4.05, 0), color="muted", width=0.5)
    c.segment((-0.35, 1), (4.05, 1), color="muted", width=0.5)
    for dx, deg in zip(shifts, (0, 20, 45)):
        pts, corners = turned(deg)
        pts = pts + [dx + 0.5, 0]
        corners = corners + [dx + 0.5, 0]
        c.region(pts, color="accent", edge="accent")
        for q in corners:
            c.point(q, r=1.2)
        c.label((dx + 0.5, -0.12), rf"{deg}^\circ", pos="below")
    c.label((-0.35, 0), "y = 0", pos="left")
    c.label((-0.35, 1), "y = 1", pos="left")

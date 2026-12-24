"""G9, Chapter 8, fig:cobd-framed. Three framed points in a surface and the map to the sphere that they give.

Each disc goes onto the sphere by eq:cobd-collapse, its centre to p and its boundary to -p. The rest of the surface goes to -p. The
program checks the signs of the three frames, their sum 1, and on a grid of a disc that the map has length 1, sends the centre to p and
the boundary to -p.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

TAU = 2 * math.pi
POINTS = [((0.55, 1.55), 20.0, 1), ((2.05, 1.93), -35.0, 1), ((2.50, 0.82), 65.0, -1)]
R, V = 0.50, 0.40


def frame(angle, sign):
    t = math.radians(angle)
    v1 = np.array([math.cos(t), math.sin(t)])
    return v1, sign * np.array([-v1[1], v1[0]])


SIGNS = [np.sign(np.linalg.det(np.array(frame(a, s)))) for _, a, s in POINTS]
assert SIGNS == [1, 1, -1] and sum(SIGNS) == 1


def collapse(u):
    r = np.linalg.norm(u)
    if r < 1e-12:
        return np.array([1.0, 0, 0])
    a = math.pi * min(1.0, 0.5 * (1 - math.cos(math.pi * min(r, 1.0))))
    return np.array([math.cos(a), *(math.sin(a) * np.asarray(u) / r)])


for x in np.linspace(-1, 1, 9):
    for y in np.linspace(-1, 1, 9):
        c = collapse((x, y))
        assert np.allclose(np.linalg.norm(c), 1)
        if x * x + y * y >= 1:
            assert np.allclose(c, (-1, 0, 0))
assert np.allclose(collapse((0, 0)), (1, 0, 0))

BLOB = [(1.65 + 1.95 * math.cos(t) * (1 + 0.07 * math.cos(3 * t + 0.5)), 1.28 + 1.42 * math.sin(t) * (1 + 0.07 * math.cos(3 * t + 0.5)))
        for t in np.linspace(0, TAU, 121)]
# The discs are disjoint and lie inside M.
assert all(math.dist(p, q) > R + 0.05 for p, _, _ in POINTS for q in BLOB)
assert all(math.dist(p, q) > 2 * R + 0.05 for p, _, _ in POINTS for q, _, _ in POINTS if p != q)
C, S = np.array([6.55, 1.28]), 1.18

ALT = ("On the left, a shaded surface M with three white discs around the points x1, x2 and x3. Each point has two arrows v1 and v2; at x1 and "
       "x2 the turn from v1 to v2 is counterclockwise, at x3 it is clockwise. An arrow f leads to a white sphere on the right, with the "
       "point p and two arrows near the top and the grey point minus p on the far side.")


@figure("g9-cobd-framed", size=(FULL, 1.95), alt=ALT)
def framed(a):
    a.path(BLOB, color="muted", width=0.9, closed=True, fill="muted!24!white")
    for i, (x, ang, s) in enumerate(POINTS):
        x = np.array(x)
        a.circle(x, R, color="series1", width=1.0, fill="white")
        v1, v2 = frame(ang, s)
        a.arrow(x, x + V * v1, color="series1", width=1.0)
        a.arrow(x, x + V * v2, color="series2", width=1.0)
        a.point(x, r=1.5)
        a.label(x - 0.17 * (v1 + v2), f"x_{i + 1}", pos="center", size="small")
    a.label((1.40, 0.30), "M", pos="center", color="ink")
    a.arrow((4.0, 1.28), (5.05, 1.28), color="ink", width=0.9)
    a.label((4.52, 1.28), "f", pos="above", gap=3)
    a.circle(C, S, color="series1", width=1.0, fill="white")
    t = np.linspace(math.pi, TAU, 61)
    tilt = 0.66                                # the height of p on the page, for a sphere that leans to the reader
    flat = math.sqrt(1 - tilt ** 2)
    a.path(np.stack([C[0] + S * np.cos(t), C[1] + flat * S * np.sin(t)], axis=1), color="muted", width=0.5)
    a.path(np.stack([C[0] + S * np.cos(t), C[1] - flat * S * np.sin(t)], axis=1), color="muted", width=0.5, dash="dashed")
    p, q = C + (0, tilt * S), C - (0, tilt * S)
    a.arrow(p, p + (V, 0), color="series1", width=1.0)
    a.arrow(p, p + (0, V * flat), color="series2", width=1.0)
    a.point(p, r=1.7)
    a.label(p, "p", pos="below left", gap=3)
    a.point(q, color="muted", r=2.6)
    a.label(q, "-p", pos="above", gap=5)

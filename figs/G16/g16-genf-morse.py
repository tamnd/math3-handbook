"""G16, Chapter 12, fig:genf-morse. The sets of the proof of the Morse inequality for a saddle in the plane.

f = y^2 - x^2, with x for v_- and y for v_+, e = 0.3 and a box with the half side 1. B is the set f < -e, Y the set
f < e, and W is B with the part of Y in the box. The arrows are parts of orbits (x e^{2t}, y e^{-2t}) of the flow of
-grad f. The program asserts that f decreases along them and that the flow for a fixed time takes a grid of points of
Y into W.
"""

import math

import numpy as np

from mhb.figlib import figure, style

EPS, R = 0.3, 1.75


def f(x, y):
    return y**2 - x**2


def flow(p, t):
    return np.array([p[0] * math.exp(2 * t), p[1] * math.exp(-2 * t)])


g = np.linspace(-R, R, 141)
X, Y = np.meshgrid(g, g)
X, Y = X[f(X, Y) < EPS], Y[f(X, Y) < EPS]
X1, Y1 = X * math.exp(0.6), Y * math.exp(-0.6)
assert ((f(X1, Y1) < -EPS) | ((np.abs(X1) < 1) & (np.abs(Y1) < 1) & (f(X1, Y1) < EPS))).all()

T = np.linspace(0, R, 121)
SMALL = [(x, math.sqrt(max(x * x - EPS, 0))) for x in np.linspace(math.sqrt(EPS), R, 121)]
UP = [(x, math.sqrt(x * x + EPS)) for x in np.linspace(-R, R, 201) if x * x + EPS < R * R]
TOP = UP[-1][0]
assert all(math.isclose(f(*p), -EPS, abs_tol=1e-9) for p in SMALL)
assert all(math.isclose(f(*p), EPS, abs_tol=1e-9) for p in UP)
IN = [(x, y) for x, y in UP if y <= 1]
XI = math.sqrt(1 - EPS)
IN = [(-XI, 1), *IN, (XI, 1)]
IN = sorted(set(IN))
STARTS = [(0.62, 0.8), (0.95, 1.05), (1.2, 1.28)]


def side(s):
    """The part of B on one side."""
    return [(s * R, -SMALL[-1][1])] + [(s * x, -y) for x, y in SMALL[::-1]] + [(s * x, y) for x, y in SMALL]


ALT = (
    "Two squares with a saddle point at the center. (a) A dark blue region B on the left and one on the right, "
    "each with a curved boundary. A light blue region Y between them fills the space between an upper and a lower "
    "curve. A dashed square P stands around the center. (b) The same, but the light region W ends at the dashed "
    "square. Twelve orange arrows, three near each corner of the dashed square, go outward to the left and the "
    "right, toward the dark regions."
)


@figure("g16-genf-morse", size=(5.0, 2.6), panels=2, alt=ALT)
def morse(a, b):
    for c in (a, b):
        c.view(-R - 0.05, R + 0.05, -R - 0.05, R + 0.05)
    full = [(-R, R), *[p for p in UP], (R, R), (R, -R), *[(x, -y) for x, y in UP[::-1]], (-R, -R)]
    a.region(full, color="series1", k=0.82)
    b.region([(-1, 1), *IN, (1, 1), (1, -1), *[(x, -y) for x, y in IN[::-1]], (-1, -1)], color="series1", k=0.82)
    for c in (a, b):
        for s in (1, -1):
            c.region(side(s), color="series1", k=0.45)
            c.path([(s * x, -y) for x, y in SMALL[::-1]] + [(s * x, y) for x, y in SMALL[1:]], color="series1",
                   width=1.2)
            c.path([(x, s * y) for x, y in UP], color="series1", width=1.0 if c is a else 0.6)
        c.polygon([(-1, -1), (1, -1), (1, 1), (-1, 1)], color="ink", width=style.VECTOR, dash="dashed")
        c.polygon([(-R, -R), (R, -R), (R, R), (-R, R)], color="ink", width=style.AXIS)
    for p in STARTS:
        run = np.array([flow(p, t) for t in np.linspace(0, 0.17, 12)])
        assert (np.diff(f(run[:, 0], run[:, 1])) < 0).all() and f(*p) < EPS and np.abs(run).max() < R
        for s in (1, -1):
            for r in (1, -1):
                b.path(run * [s, r], color="series2", width=1.0, arrow="->")
    a.point((0, 0), r=2.0)
    a.label((-1.33, 0), "B", pos="center")
    a.label((1.33, 0), "B", pos="center")
    a.label((0, 0.27), "Y", pos="center")
    a.label((0, -1), "P", pos="below")
    b.point((0, 0), r=2.0)
    b.label((0, 0.27), "W", pos="center")

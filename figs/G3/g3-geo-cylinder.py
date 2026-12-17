"""G3, Chapter 8, fig:geo-cylinder.

Left: three geodesics of the cylinder x^2 + y^2 = 1 through one point: a helix, a circle and a line. Right: the
cylinder cut along a line and unrolled onto the plane by (cos u, sin u, z) -> (u, z), a local isometry; the three
curves become straight lines (the helix in two pieces).

The method: the program checks that the helix has its second derivative along the normal (cos u, sin u, 0) of the
cylinder, so that it is a geodesic (prop:geo-principal-normal), and that the unrolling keeps its length, by sums of
short chords, to 1e-4.
"""

import math

import numpy as np

from g3kit import Scene, grid
from mhb.figlib import FULL, figure

U0, BETA, Z0, Z1 = -1.0, 0.25, -0.2, 2.1
TAU = 2 * math.pi
UA = -math.pi


def X(u, z):
    return np.array([math.cos(u), math.sin(u), z])


def helix(s):
    return X(U0 + s * math.cos(BETA), s * math.sin(BETA))


SMAX = 1.2 * TAU / math.cos(BETA)
ss = np.linspace(0, SMAX, 1201)
HELIX = np.array([helix(s) for s in ss])
h = 1e-4
for s in ss[::50]:
    acc = (helix(s + h) - 2 * helix(s) + helix(s - h)) / h ** 2
    u = U0 + s * math.cos(BETA)
    assert np.linalg.norm(np.cross(acc, [math.cos(u), math.sin(u), 0.0])) < 1e-6
FLAT = np.c_[U0 + ss * math.cos(BETA), ss * math.sin(BETA)]
length3 = np.linalg.norm(np.diff(HELIX, axis=0), axis=1).sum()
length2 = np.linalg.norm(np.diff(FLAT, axis=0), axis=1).sum()
assert abs(length3 - length2) < 1e-4 and abs(length2 - SMAX) < 1e-9
ALT = ("Two panels. Left: an upright cylinder with three curves through one point: a spiral climbing round it, a "
       "level circle, and a vertical line. Right: the cylinder cut open and laid flat as a rectangle; the circle is "
       "a level line, the vertical line stays vertical, and the spiral is a slanted straight line that leaves the "
       "right edge and comes back at the left edge.")


@figure("g3-geo-cylinder", size=(FULL, 2.4), panels=2, ratios=(0.8, 1.4), share=False, view=(-60, 18), alt=ALT)
def cylinder(a, b):
    s = Scene(a)
    s.surface(grid(X, UA, UA + TAU, Z0, Z1, 36, 8), color="light", edge="muted", width=0.03, k=(0.15, 0.7))
    s.curve(HELIX[::6], color="series1", width=1.0, bias=0.06)
    s.curve([X(t, 0) for t in np.linspace(0, TAU, 121)], color="series2", width=1.0, bias=0.06)
    s.curve([X(U0, Z0), X(U0, Z1)], color="series3", width=1.0, bias=0.06)
    s.dot(X(U0, 0), r=0.04, bias=0.2)
    s.draw()
    b.camera = None
    UB = UA + TAU
    b.region([(UA, Z0), (UB, Z0), (UB, Z1), (UA, Z1)], color="light", k=0.5, edge="muted", width=0.4)
    cut = np.searchsorted(FLAT[:, 0], UB)
    z = (UB - U0) * math.tan(BETA)
    b.curve(list(FLAT[:cut]) + [(UB, z)], color="series1", width=1.0)
    b.curve([(UA, z)] + [(x - TAU, y) for x, y in FLAT[cut:]], color="series1", width=1.0)
    b.segment((UA, 0), (UB, 0), color="series2", width=1.0)
    b.segment((U0, Z0), (U0, Z1), color="series3", width=1.0)
    b.point((U0, 0))
    b.label((UB, Z0), "u", pos="below left", size="footnotesize")
    b.label((UA, Z1), "z", pos="left", size="footnotesize")

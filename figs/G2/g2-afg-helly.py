"""G2, Chapter 5, fig:afg-helly. Helly's theorem in the plane.

(a) Three strips along the sides of an equilateral triangle of side 2, each of width 0.3. Each two strips meet near
the common corner of their sides, but no point lies in all three, since the width is less than the inradius
1/sqrt(3). (b) Four discs of radius 1.25 with centres at distance 1 from the origin. Each three meet, and the origin
lies in all four. The program checks these facts.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

V = [np.array([math.cos(t), math.sin(t)]) * (2 / math.sqrt(3)) for t in np.radians([90, 210, 330])]
assert all(np.isclose(np.linalg.norm(V[i] - V[i - 1]), 2) for i in range(3))
W = 0.3
INRADIUS = 1 / math.sqrt(3)
assert W < INRADIUS


def strip(i):
    """The strip of width W inside the triangle along the side from V[i] to V[i + 1], extended a little."""
    p, q = V[i], V[(i + 1) % 3]
    u = (q - p) / np.linalg.norm(q - p)
    n = np.array([-u[1], u[0]])
    if n @ (-p) < 0:
        n = -n
    p, q = p - 0.25 * u, q + 0.25 * u
    return [p, q, q + W * n, p + W * n]


R4 = 1.25
CEN4 = [np.array([math.cos(t), math.sin(t)]) for t in np.radians([20, 120, 200, 290])]
assert all(np.linalg.norm(p) < R4 for p in CEN4)

ALT = ("Two panels. Left: three shaded strips that run along the three sides of a triangle; each two overlap near a "
       "corner, and the middle of the triangle is empty. Right: four overlapping circles whose common part holds the "
       "marked centre point.")

COLS = ["series1", "series2", "series3", "series4"]


@figure("g2-afg-helly", size=(FULL, 2.0), panels=2, alt=ALT)
def helly(a, b):
    for i in range(3):
        a.region(strip(i), color=COLS[i], k=0.7, edge=COLS[i], width=0.6)
    for p, col in zip(CEN4, COLS):
        b.circle(p, R4, color=col, width=0.9)
    b.point((0, 0), color="ink", r=2.0)

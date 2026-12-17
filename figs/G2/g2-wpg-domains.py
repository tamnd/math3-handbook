"""G2, Chapter 4, fig:wpg-domains. Fundamental domains of p1, p2, p4m and p6m.

Each shaded polygon is a fundamental domain. The program checks that its area is the area of a cell divided by the
order of the point group, and that each of 400 random points of the plane lies in exactly one image of the domain.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure
from wpgkit import draw_copies, motif_for, wallpaper

NAMES = ["p1", "p2", "p4m", "p6m"]


def domain(name, g):
    u, v = g.u, g.v
    z = np.zeros(2)
    return {"p1": [z, u, u + v, v], "p2": [z, u, u + v / 2, v / 2],
            "p4m": [z, np.array([0.5, 0.0]), np.array([0.5, 0.5])],
            "p6m": [z, np.array([0.5, 0.0]), np.array([0.5, math.sqrt(3) / 6])]}[name]


def area(P):
    return 0.5 * abs(sum(P[i][0] * P[i - 1][1] - P[i - 1][0] * P[i][1] for i in range(len(P))))


def cross(a, b):
    return a[0] * b[1] - a[1] * b[0]


def inside(P, x):
    s = [cross(P[i] - P[i - 1], x - P[i - 1]) for i in range(len(P))]
    return all(t > 1e-9 for t in s) or all(t < -1e-9 for t in s)


rng = np.random.default_rng(4)
for name in NAMES:
    g = wallpaper(name)
    D = domain(name, g)
    cellarea = abs(g.u[0] * g.v[1] - g.u[1] * g.v[0])
    assert math.isclose(area(D), cellarea / len(g.reps))
    for x in rng.uniform(-0.3, 1.3, size=(400, 2)):
        hits = sum(inside(D, np.linalg.solve(A, x - c)) for A, c in g.elements(4))
        assert hits == 1, (name, x, hits)

ALT = ("Four wallpaper patterns of flags, p1, p2, p4m and p6m, each with one coloured polygon outlined: a "
       "parallelogram cell for p1, half a cell for p2, a right isosceles triangle with one eighth of a square cell "
       "for p4m, and a triangle with angles 30, 60 and 90 degrees for p6m.")


@figure("g2-wpg-domains", size=(FULL, 1.6), panels=4, alt=ALT)
def domains(*cs):
    for c, name in zip(cs, NAMES):
        g = wallpaper(name)
        win = (-0.15, 1.45, -0.15, 1.25)
        c.view(*win)
        motif, _ = motif_for(g)
        draw_copies(c, g.copies(motif, win), light=0.2)
        D = domain(name, g)
        c.region(D, k=0.7, edge="accent", width=1.1)
        c.caption = name

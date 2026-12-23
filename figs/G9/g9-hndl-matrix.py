"""G9, Chapter 7, fig:hndl-matrix. An attaching circle on a surface of genus 2 that is cut open along two belt circles.

The cut surface is a sphere with four holes, drawn as a plane with four holes. The circle B_i gives the two holes (i, -1) and
(i, +1). A crossing with the sign + goes into the hole (i, -1) and comes out of (i, +1). The attaching circle S has the crossings
1 (+, with B_1), 2 (-, with B_2), 3 (+, with B_1) and 4 (-, with B_1) in this order. The program checks that the four arcs join
the crossings in this order, that they do not meet, that they stay out of the holes, and that the points on the two holes of
B_1 have opposite cyclic orders, as the gluing needs.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure
from mhb.figlib.tikz import tint

R = 0.42
HOLES = {(2, -1): (-3.0, 0), (1, -1): (-1.15, 0), (1, 1): (1.15, 0), (2, 1): (3.0, 0)}
SIGN = {1: 1, 2: -1, 3: 1, 4: -1}
BELT = {1: 1, 2: 2, 3: 1, 4: 1}
PLACE = {(1, 1): {1: 0, 3: 120, 4: 240}, (1, -1): {3: 180, 4: 60, 1: 300}, (2, 1): {2: 180}, (2, -1): {2: 0}}


def at(hole, crossing):
    a = math.radians(PLACE[hole][crossing])
    return np.array(HOLES[hole]) + R * np.array([math.cos(a), math.sin(a)])


def hole_in(k):
    return (BELT[k], -SIGN[k])


def hole_out(k):
    return (BELT[k], SIGN[k])


def spline(points, n=40):
    """The curve of Catmull and Rom through the points, with the ends doubled."""
    p = [np.asarray(x, float) for x in points]
    p = [2 * p[0] - p[1]] + p + [2 * p[-1] - p[-2]]
    out = []
    for a, b, c, d in zip(p, p[1:], p[2:], p[3:]):
        for s in np.linspace(0, 1, n, endpoint=False):
            out.append(0.5 * (2 * b + (c - a) * s + (2 * a - 5 * b + 4 * c - d) * s ** 2 + (3 * b - a - 3 * c + d) * s ** 3))
    return np.array(out + [p[-2]])


def big(side):
    """The arc around the hole of B_2 on one side."""
    s = side
    return [(s * 1.35, 0.92), (s * 2.3, 1.02), (s * 3.25, 0.86), (s * 3.78, 0), (s * 3.25, -0.86), (s * 2.3, -1.02),
            (s * 1.35, -0.92)]


ARCS = {1: spline([at(hole_out(1), 1), at(hole_in(2), 2)]),
        2: spline([at(hole_out(2), 2), at(hole_in(3), 3)]),
        3: spline([at(hole_out(3), 3)] + big(1) + [at(hole_in(4), 4)]),
        4: spline([at(hole_out(4), 4)] + big(-1) + [at(hole_in(1), 1)])}
for i, p in ARCS.items():
    for h in HOLES.values():
        assert np.linalg.norm(p[1:-1] - h, axis=1).min() > R - 1e-9
    for j, q in ARCS.items():
        if i < j:
            assert min(np.linalg.norm(q - x, axis=1).min() for x in p) > 0.15
turn = lambda h: [k for k, _ in sorted(PLACE[h].items(), key=lambda it: it[1])]
one, two = turn((1, 1)), turn((1, -1))[::-1]
assert any(one == two[i:] + two[:i] for i in range(3))
total = {b: sum(s for k, s in SIGN.items() if BELT[k] == b) for b in (1, 2)}
assert total == {1: 1, 2: -1}

ALT = ("A shaded plane with four round holes in a row. The two inner holes are marked B_1 and the two outer ones B_2. Four arcs with "
       "arrows join the holes. Three crossings with the signs plus, plus, minus are on the edge of each hole B_1, and one with "
       "the sign minus on the edge of each hole B_2. Two of the arcs go around the outer holes.")


@figure("g9-hndl-matrix", size=(FULL * 0.98, 2.0), alt=ALT)
def matrix(ax):
    ax.rounded_rect(-4.3, -1.4, 4.3, 1.4, 0.5, color=None, fill=tint("muted", 0.86), layer=0)
    for k, p in ARCS.items():
        ax.path(p, color="series2", width=1.3)
        m = len(p) // 2
        ax.path(p[m - 3:m + 1], color="series2", width=1.3, arrow="->")
    for (i, s), c in HOLES.items():
        ax.circle(c, R, color="series1", width=1.4, fill="white")
        ax.label(c, f"B_{i}", pos="center", color="series1")
    for h, places in PLACE.items():
        for k, deg in places.items():
            ax.point(at(h, k), color="ink", r=1.9)
            a = {0: 38, 180: 142, 60: 5, 120: 175, 240: 185, 300: 355}[deg]
            ax.label(at(h, k), f"{k}^{{{'+' if SIGN[k] > 0 else '-'}}}", pos=a, size="footnotesize", gap=4)
    ax.label((0, -1.12), "N_1", pos="center", color="muted")
    ax.label((2.3, 1.02), "S", pos="above", color="series2", gap=3)

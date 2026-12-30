"""C17, Chapter 10, fig:hpbl-ovals. The quartic curve det(I + x A + y B) = 0 with its two ovals.

For each angle theta the matrix M = cos(theta) A + sin(theta) B has two negative eigenvalues mu_4 <= mu_3 < 0. The ray
s (cos theta, sin theta), s > 0, meets the curve at s = 1/|mu_4| (inner oval) and s = 1/|mu_3| (outer oval). The
inner oval bounds the set where I + x A + y B is positive definite (shaded). The four marked points are the zeros of
p(x, 0): x = 1, 3 and -3 +- 1.5 sqrt 2.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

A = np.array([[3, 0, 1, 0], [0, -3, 0, 0], [1, 0, 1, 0], [0, 0, 0, -1]]) / 3
B = np.array([[0, 3, 0, 0], [3, 0, 0, 1], [0, 0, 0, 1], [0, 1, 1, 0]]) / 3


def p81(x, y):
    return (81 - 99 * x ** 2 - 99 * y ** 2 + 12 * x ** 3 - 12 * x * y ** 2 + 6 * x ** 4 + 16 * x ** 2 * y ** 2
            - 6 * x * y ** 3 + 9 * y ** 4)


def radii(t):
    mu = np.linalg.eigvalsh(math.cos(t) * A + math.sin(t) * B)
    neg = sorted(m for m in mu if m < 0)
    assert len(neg) == 2
    return 1 / abs(neg[0]), 1 / abs(neg[1])


TS = np.linspace(0, 2 * math.pi, 361)[:-1]
INNER = [(radii(t)[0] * math.cos(t), radii(t)[0] * math.sin(t)) for t in TS]
OUTER = [(radii(t)[1] * math.cos(t), radii(t)[1] * math.sin(t)) for t in TS]
for x, y in INNER + OUTER:
    assert abs(np.linalg.det(np.eye(4) + x * A + y * B) * 81 - p81(x, y)) < 1e-8
    assert abs(p81(x, y)) < 1e-6
ZEROS = [1.0, 3.0, -3 + 1.5 * math.sqrt(2), -3 - 1.5 * math.sqrt(2)]
for x in ZEROS:
    assert abs(p81(x, 0)) < 1e-9

ALT = ("A quartic curve in the plane made of two closed curves, one inside the other, around the origin. The inner "
       "curve is a convex oval, shaded, that crosses the x axis at about minus 0.88 and 1. The outer curve is larger "
       "and not convex; it crosses the x axis at about minus 5.12 and 3. The four crossing points are marked.")


@figure("c17-hpbl-ovals", size=(FULL, 3.4), alt=ALT)
def ovals(a):
    a.view(-5.9, 4.1, -3.7, 4.3)
    a.axes(-5.6, 3.6, -3.4, 3.9, xlabel="x", ylabel="y", xticks=(), yticks=(), over=0.25)
    a.region(INNER, color="accent", k=0.8, edge="accent", width=1.2)
    a.path(OUTER, color="accent", width=1.2, closed=True)
    a.point((1.0, 0), "1", pos="below right", halo=True)
    a.point((3.0, 0), "3", pos="below right", halo=True)
    a.point((ZEROS[2], 0), "-0.88", pos="below left", halo=True)
    a.point((ZEROS[3], 0), "-5.12", pos="below right", halo=True)

"""G5, Chapter 7, fig:exc-subdivision. A triangle after one, two and three barycentric subdivisions.

The triangle has vertices (0, 0), (1, 0) and (1/2, sqrt(3)/2). One subdivision step replaces a triangle [p, q, r]
by the six triangles [p, b(pq), b(pqr)] and the like, one for each order of the vertices, where b is the barycenter.
Panel k shows level k for k = 1, 2, 3. The program counts the vertices, edges and triangles of each level, checks
them against 7, 12, 6 and 25, 60, 36 and 121, 336, 216, checks V - E + F = 1, checks that the areas add up to the
area of the triangle, and checks that the largest diameter shrinks by the factor 2/3 at least at each step.
"""

import itertools
import math

import numpy as np

from mhb.figlib import FULL, figure, tint

T0 = (np.array([0.0, 0.0]), np.array([1.0, 0.0]), np.array([0.5, math.sqrt(3) / 2]))


def step(tris):
    out = []
    for t in tris:
        g = sum(t) / 3
        for i, j, k in itertools.permutations(range(3)):
            out.append((t[i], (t[i] + t[j]) / 2, g))
    return out


def key(p):
    return (round(float(p[0]), 9), round(float(p[1]), 9))


def counts(tris):
    vs = {key(p) for t in tris for p in t}
    es = {frozenset((key(t[i]), key(t[j]))) for t in tris for i in range(3) for j in range(i + 1, 3)}
    return len(vs), len(es), len(tris)


def area(t):
    u, v = t[1] - t[0], t[2] - t[0]
    return abs(u[0] * v[1] - u[1] * v[0]) / 2


def diam(t):
    return max(np.linalg.norm(t[i] - t[j]) for i in range(3) for j in range(i + 1, 3))


LEVELS = [[T0]]
for _ in range(3):
    LEVELS.append(step(LEVELS[-1]))

EXPECT = {1: (7, 12, 6), 2: (25, 60, 36), 3: (121, 336, 216)}
for k, want in EXPECT.items():
    v, e, f = counts(LEVELS[k])
    assert (v, e, f) == want, (k, v, e, f)
    assert v - e + f == 1
    assert abs(sum(area(t) for t in LEVELS[k]) - area(T0)) < 1e-12
for k in range(3):
    assert max(diam(t) for t in LEVELS[k + 1]) <= 2 / 3 * max(diam(t) for t in LEVELS[k]) + 1e-12

ALT = ("Three copies of an equilateral triangle cut into smaller triangles. The first is cut into 6 triangles by the "
       "lines from each corner to the middle of the opposite side. The second cuts each of these 6 in the same way, "
       "into 36 triangles, and the third into 216 thin triangles.")

WIDTHS = {1: 0.7, 2: 0.5, 3: 0.3}


def draw(c, k):
    c.view(-0.05, 1.05, -0.2, 0.92)
    c.polygon([tuple(p) for p in T0], fill=tint("accent", 0.92), color=None)
    for t in LEVELS[k]:
        c.polygon([tuple(p) for p in t], color="accent", width=WIDTHS[k])
    c.polygon([tuple(p) for p in T0], color="ink", width=1.0)
    c.label((0.5, -0.05), "\\operatorname{Sd}^{%d} \\Delta" % k, pos="below")


@figure("g5-exc-subdivision", size=(FULL, 1.75), panels=3, alt=ALT)
def plot(a, b, c):
    for cv, k in zip((a, b, c), (1, 2, 3)):
        draw(cv, k)

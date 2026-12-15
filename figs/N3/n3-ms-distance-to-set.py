"""N3, Chapter 1, fig:ms-distance-to-set.

The distance d(x, A) from a point x to a set A of the plane is the radius of the largest open ball about x that misses
A. The ball of that radius touches A at a nearest point a. A second point y has d(y, A) <= d(y, x) + d(x, A), the
bound behind the Lipschitz property of x -> d(x, A).

The method: A is a convex polygon; the distance from a point to A is the least distance to its edges (each by the
projection onto the segment). The program checks that no sampled point of A lies inside the ball, that a is on the
boundary of the ball, and the inequality |d(x, A) - d(y, A)| <= d(x, y) on random pairs.
"""

import math
import random

import numpy as np

from mhb.figlib import FULL, figure

A = [np.array(p, float) for p in [(0, 0), (2.2, -0.3), (2.8, 1.2), (1.2, 2.0), (-0.2, 1.3)]]
X = np.array([4.0, 2.2])
Y = np.array([3.6, 0.0])


def near_on_segment(p, q, x):
    t = max(0.0, min(1.0, float((x - p) @ (q - p) / ((q - p) @ (q - p)))))
    return p + t * (q - p)


def nearest(x):
    cands = [near_on_segment(A[i], A[(i + 1) % len(A)], x) for i in range(len(A))]
    return min(cands, key=lambda a: np.linalg.norm(x - a))


def dist(x):
    return float(np.linalg.norm(x - nearest(x)))


r, a0 = dist(X), nearest(X)
rng = random.Random(7)
for _ in range(4000):          # random points of A as convex combinations: none is inside the ball
    w = np.array([rng.random() for _ in A])
    w /= w.sum()
    assert np.linalg.norm(sum(wi * p for wi, p in zip(w, A)) - X) >= r - 1e-9
for _ in range(2000):
    u, v = np.array([rng.uniform(3, 6), rng.uniform(-1, 4)]), np.array([rng.uniform(3, 6), rng.uniform(-1, 4)])
    assert abs(dist(u) - dist(v)) <= np.linalg.norm(u - v) + 1e-12
assert abs(np.linalg.norm(X - a0) - r) < 1e-12
ALT = ("A shaded five-sided set A and a point x to its upper right. A dashed circle about x touches A at one point a, "
       "and a thick segment from x to a is labelled d(x, A). A second point y lies below x, with a thin segment from "
       "y to its nearest point of A and a dashed segment from y to x.")


@figure("n3-ms-distance-to-set", size=(FULL, 2.6), alt=ALT)
def distset(c):
    c.view(-0.6, 5.8, -0.9, 3.9)
    c.region([tuple(p) for p in A])
    c.path([tuple(p) for p in A], color="accent", width=0.8, closed=True)
    c.label((1.1, 0.8), "A", pos="center")
    c.circle(tuple(X), r, color="muted", width=0.6, dash="dashed")
    c.segment(tuple(X), tuple(a0), color="accent", width=1.4)
    c.label(tuple((X + a0) / 2), r"d(x, A)", pos="above left", size="footnotesize")
    b0 = nearest(Y)
    c.segment(tuple(Y), tuple(b0), color="ink", width=0.6)
    c.segment(tuple(X), tuple(Y), color="ink", width=0.6, dash="dashed")
    c.label(tuple((X + Y) / 2), r"d(x, y)", pos="right", size="footnotesize")
    c.point(tuple(X), "x", pos="above right")
    c.point(tuple(Y), "y", pos="right")
    c.point(tuple(a0), "a", pos="above")
    c.point(tuple(b0), color="ink")

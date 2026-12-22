"""A9, Chapter 9, fig:dynk-e8-petrie. The 240 roots of E_8 in the plane that a product of the simple reflections turns by
12 degrees.

The program lists the roots of prop:dynk-exceptional-roots, computes the powers of the product of the eight simple
reflections and finds that the 30th is the first one that is the identity. It checks that the projections lie on eight
circles with 30 points each. The lines join pairs of roots at 60 degrees: two roots of the outer circle, or one of the
outer and one of the next circle.
"""

import math
from collections import Counter
from itertools import combinations, product

import numpy as np

from mhb.figlib import figure


def reflection(a):
    a = np.array(a, float)
    return np.eye(len(a)) - 2 * np.outer(a, a) / (a @ a)


def plane(simple, h):
    """An orthonormal basis of the plane that the product w of the simple reflections turns by 360/h degrees."""
    w = np.eye(len(simple[0]))
    for a in simple:
        w = w @ reflection(a)
    order = next(k for k in range(1, 100) if np.allclose(np.linalg.matrix_power(w, k), np.eye(len(w))))
    assert order == h
    s = (w + w.T) / 2                                     # on the plane this is multiplication by cos(360/h)
    values, vectors = np.linalg.eigh(s)
    top = [k for k, x in enumerate(values) if abs(x - math.cos(2 * math.pi / h)) < 1e-9]
    assert len(top) == 2
    b = vectors[:, top]
    turn = b.T @ w @ b
    assert np.allclose(turn @ turn.T, np.eye(2)) and abs(turn[0, 0] - math.cos(2 * math.pi / h)) < 1e-9
    return b


def rings(points):
    """The radii of the points, with the number of points on each circle."""
    return Counter(round(float(math.hypot(*p)), 6) for p in points)


ROOTS = [tuple(s if k == i else t if k == j else 0 for k in range(8)) for i, j in combinations(range(8), 2)
         for s in (1, -1) for t in (1, -1)]
ROOTS += [tuple(s / 2 for s in v) for v in product((1, -1), repeat=8) if math.prod(v) == 1]
SIMPLE = [(0.5, -0.5, -0.5, -0.5, -0.5, -0.5, -0.5, 0.5), (1, 1, 0, 0, 0, 0, 0, 0)]
SIMPLE += [tuple(1 if k == i - 2 else -1 if k == i - 3 else 0 for k in range(8)) for i in range(3, 9)]
assert len(set(ROOTS)) == 240 and set(SIMPLE) <= set(ROOTS)
B = plane(SIMPLE, 30)
P = {v: np.array(v) @ B for v in ROOTS}
RINGS = rings(P.values())
assert len(RINGS) == 8 and set(RINGS.values()) == {30}
RADII = sorted(RINGS, reverse=True)
R = RADII[0]
CIRCLE = [[v for v in ROOTS if abs(math.hypot(*P[v]) - r) < 1e-5] for r in RADII]
T = math.atan2(*reversed(P[CIRCLE[0][0]]))
TURN = np.array([[math.cos(T), -math.sin(T)], [math.sin(T), math.cos(T)]])
P = {v: tuple(p @ TURN / R) for v, p in P.items()}


def sixty(u, v):
    return abs(sum(x * y for x, y in zip(u, v)) - 1) < 1e-9       # the squared lengths are 2, so (u, v) = 1


OUTER = [(u, v) for u, v in combinations(CIRCLE[0], 2) if sixty(u, v)]
NEXT = [(u, v) for u in CIRCLE[0] for v in CIRCLE[1] if sixty(u, v)]
assert OUTER and NEXT and len(OUTER) % 15 == 0 and len(NEXT) % 30 == 0

ALT = ("Two hundred and forty points on eight circles around the origin, thirty points on each. Lines join points of the "
       "outer circle to each other and to points of the next circle, and they form a pattern that repeats every twelve "
       "degrees.")


@figure("a9-dynk-e8-petrie", size=(3.6, 3.6), alt=ALT)
def e8(c):
    c.view(-1.04, 1.04, -1.04, 1.04)
    for u, v in NEXT:
        c.segment(P[u], P[v], color="light", width=0.25)
    for u, v in OUTER:
        c.segment(P[u], P[v], color="accent", width=0.3)
    for v in ROOTS:
        c.point(P[v], r=1.25)

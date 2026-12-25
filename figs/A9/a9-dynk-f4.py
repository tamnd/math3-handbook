"""A9, Chapter 9, fig:dynk-f4. The 48 roots of F_4 in the plane that a product of the simple reflections turns by 30
degrees.

The program lists the roots of prop:dynk-exceptional-roots, finds the order 12 of the product of the four simple
reflections and the plane, and checks that the long roots and the short roots each lie on two circles with 12 points.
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


LONG = [tuple(s if k == i else t if k == j else 0 for k in range(4)) for i, j in combinations(range(4), 2)
        for s in (1, -1) for t in (1, -1)]
SHORT = [tuple(s if k == i else 0 for k in range(4)) for i in range(4) for s in (1, -1)]
SHORT += [tuple(s / 2 for s in v) for v in product((1, -1), repeat=4)]
SIMPLE = [(0, 1, -1, 0), (0, 0, 1, -1), (0, 0, 0, 1), (0.5, -0.5, -0.5, -0.5)]
assert len(set(LONG)) == 24 and len(set(SHORT)) == 24 and set(SIMPLE) <= set(LONG + SHORT)
B = plane(SIMPLE, 12)
P = {v: np.array(v) @ B for v in LONG + SHORT}
LR, SR = rings([P[v] for v in LONG]), rings([P[v] for v in SHORT])
assert sorted(LR.values()) == [12, 12] and sorted(SR.values()) == [12, 12]
R = max(LR)
far = next(P[v] for v in LONG if abs(math.hypot(*P[v]) - R) < 1e-6)
T = math.atan2(far[1], far[0])                            # turn the picture so that one long root is on the right
TURN = np.array([[math.cos(T), -math.sin(T)], [math.sin(T), math.cos(T)]])
P = {v: p @ TURN / R for v, p in P.items()}

ALT = ("Forty-eight points on four circles around the origin, with twelve points at equal angles on each circle. The "
       "points of the outer circle and of one inner circle are long roots, drawn in ink. The other two circles have the "
       "short roots, drawn in color. The circles are thin gray lines.")


@figure("a9-dynk-f4", size=(3.0, 3.0), alt=ALT)
def f4(c):
    c.view(-1.1, 1.1, -1.1, 1.1)
    for r in sorted(set(LR) | set(SR)):
        c.circle((0, 0), r / R, color="light", width=0.5)
    c.point((0, 0), r=0.9, color="muted")
    for v in LONG:
        c.point(tuple(P[v]), r=2.2)
    for v in SHORT:
        c.point(tuple(P[v]), r=2.2, color="accent")

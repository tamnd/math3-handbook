"""G12, Chapter 12, fig:mahl-anisotropic.

The disk x^2 + y^2 < 3 with the images of the triangle (0, 0), (1, 0), (1, 1) under the group that three integer
reflections of the form Q = x^2 + y^2 - 3 z^2 generate.

The program checks that the reflections are integer matrices that preserve Q, that folding brings random points into the
triangle, the three angles, and that each integer matrix of the group of Q with entries of size at most 12 is, up to the
sign, a word in the reflections.
"""

import math
import random
from itertools import product as pairs

import numpy as np

from mhb.figlib import FULL, figure, tint

J = np.diag([1, 1, -3])
ROOTS = [np.array(e) for e in ((1, -1, 0), (0, 1, 0), (-3, 0, -1))]


def reflection(e):
    q = e @ J @ e
    m = np.eye(3, dtype=int) * q - 2 * np.outer(e, e @ J)
    assert not (m % q).any()
    return m // q


S = [reflection(e) for e in ROOTS]
for s in S:
    assert (s.T @ J @ s == J).all() and (s @ s == np.eye(3, dtype=int)).all()
CORNERS = [np.array(v) for v in ((0, 0, 1), (1, 0, 1), (1, 1, 1))]
for a, b, k in ((0, 1, 4), (0, 2, 6), (1, 2, 2)):
    e, f = ROOTS[a], ROOTS[b]
    cos = -(e @ J @ f) / math.sqrt((e @ J @ e) * (f @ J @ f))
    assert abs(cos - math.cos(math.pi / k)) < 1e-12
for v in CORNERS:
    assert all(v @ J @ e >= 0 for e in ROOTS)


def fold(v):
    """Reflect v into the triangle; return the word as a matrix."""
    w = np.eye(3, dtype=int)
    for _ in range(500):
        for e, s in zip(ROOTS, S):
            if v @ J @ e < -1e-9:
                v, w = s @ v, s @ w
                break
        else:
            return v, w
    raise AssertionError


R = random.Random(8)
for _ in range(2000):
    r, a = 0.98 * math.sqrt(3 * R.random()), R.uniform(0, 2 * math.pi)
    fold(np.array([r * math.cos(a), r * math.sin(a), 1.0]))
# All integer matrices that preserve Q with entries of size at most B.
B = 12
VEC = [np.array(v) for v in pairs(range(-B, B + 1), repeat=3)]
ONE = [v for v in VEC if v @ J @ v == 1]
NEG = [v for v in VEC if v @ J @ v == -3 and v[2] > 0]
INNER = np.array([0.7, 0.3, 1.0])
count = 0
for w in NEG:
    first = [u for u in ONE if u @ J @ w == 0]
    for u in first:
        for v in first:
            if u @ J @ v == 0:
                h = np.column_stack([u, v, w])
                assert (h.T @ J @ h == J).all()
                p, g = fold(h @ INNER)
                assert (g @ h == np.eye(3, dtype=int)).all()
                count += 1
assert count > 100
TILES = {}
NEW = [np.eye(3, dtype=int)]
TILES[NEW[0].tobytes()] = (NEW[0], 0)
while NEW:
    nxt = []
    for g in NEW:
        d = TILES[g.tobytes()][1]
        for s in S:
            h = g @ s
            if h.tobytes() in TILES:
                continue
            pts = [h @ v for v in CORNERS]
            pts = [(p[0] / p[2], p[1] / p[2]) for p in pts]
            if max(math.dist(pts[i], pts[j]) for i in range(3) for j in range(i)) < 0.035:
                continue
            TILES[h.tobytes()] = (h, d + 1)
            nxt.append(h)
    NEW = nxt
ALT = ("A disk cut into many triangles by straight chords. The triangles become smaller toward the circle, and light and white "
       "ones alternate. A dark triangle has a corner at the center.")


@figure("g12-mahl-anisotropic", size=(0.62 * FULL, 3.2), alt=ALT)
def picture(c):
    for h, d in TILES.values():
        pts = [h @ v for v in CORNERS]
        pts = [(p[0] / p[2], p[1] / p[2]) for p in pts]
        if d == 0:
            c.polygon(pts, fill="accent", color="ink", width=0.8, layer=3)
        elif d % 2 == 0:
            c.polygon(pts, fill=tint("accent", 0.7), color="accent", width=0.0, layer=1)
    c.circle((0, 0), math.sqrt(3), color="ink", width=1.0, layer=4)

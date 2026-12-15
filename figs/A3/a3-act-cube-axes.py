"""A3, Chapter 4, fig:act-cube-axes. The axes of the rotations of a cube.

The rotations of the cube [-1, 1]^3 are the 24 signed permutation matrices of determinant 1. The program sorts the
23 rotations other than the identity by their axis: 3 axes through the centres of opposite faces carry 3 rotations
each (quarter turns and a half turn), 4 axes through opposite corners carry 2 each (turns by a third), and 6 axes
through the midpoints of opposite edges carry 1 each (a half turn). 1 + 9 + 8 + 6 = 24.
"""

import itertools

import numpy as np

from mhb.figlib import FULL, figure

ROTS = []
for p in itertools.permutations(range(3)):
    for s in itertools.product((1, -1), repeat=3):
        m = np.zeros((3, 3), dtype=int)
        for i in range(3):
            m[i, p[i]] = s[i]
        if round(np.linalg.det(m)) == 1:
            ROTS.append(m)
assert len(ROTS) == 24


def axis(m):
    w, v = np.linalg.eig(m.astype(float))
    k = int(np.argmin(abs(w - 1)))
    a = np.real(v[:, k])
    a = a / np.max(abs(a))
    a = np.round(a).astype(int)
    if tuple(a) < tuple(-a):
        a = -a
    return tuple(a)


KIND = {"face": {}, "corner": {}, "edge": {}}
for m in ROTS:
    if (m == np.eye(3, dtype=int)).all():
        continue
    a = axis(m)
    nz = sum(1 for x in a if x != 0)
    kind = {1: "face", 3: "corner", 2: "edge"}[nz]
    KIND[kind].setdefault(a, []).append(m)
COUNT = {k: (len(v), sorted({len(x) for x in v.values()})) for k, v in KIND.items()}
assert COUNT == {"face": (3, [3]), "corner": (4, [2]), "edge": (6, [1])}
assert 1 + 3 * 3 + 4 * 2 + 6 * 1 == 24


def P(x, y, z):
    return (x + 0.42 * y, z + 0.34 * y)


ALT = ("Three cubes. In the first a line passes through the centres of the top and the bottom faces: 3 such axes, "
       "each with 3 rotations, give 9. In the second a line passes through two opposite corners: 4 such axes, each "
       "with 2 rotations, give 8. In the third a line passes through the midpoints of two opposite edges: 6 such "
       "axes, each with 1 rotation, give 6. With the identity, 1 + 9 + 8 + 6 = 24.")


def cube(c):
    V = {(x, y, z): P(x, y, z) for x in (0, 1) for y in (0, 1) for z in (0, 1)}
    for a, b in itertools.combinations(V, 2):
        if sum(abs(i - j) for i, j in zip(a, b)) == 1:
            hidden = (0, 1, 0) in (a, b)
            c.segment(V[a], V[b], color="muted" if hidden else "ink", width=0.5 if hidden else 0.8,
                      dash="dashed" if hidden else "solid")


def through(c, p, q):
    p, q = np.array(p, float), np.array(q, float)
    d = q - p
    c.segment(P(*(p - 0.3 * d)), P(*p), color="accent", width=1.0)
    c.segment(P(*p), P(*q), color="accent", width=0.7, dash="dashed")
    c.segment(P(*q), P(*(q + 0.3 * d)), color="accent", width=1.0)
    c.point(P(*p), color="accent", r=1.8)
    c.point(P(*q), color="accent", r=1.8)


@figure("a3-act-cube-axes", size=(FULL, 2.2), panels=3, alt=ALT)
def axes(a, b, c):
    cube(a)
    through(a, (0.5, 0.5, 0), (0.5, 0.5, 1))
    a.caption = r"faces: $3 \cdot 3 = 9$"
    cube(b)
    through(b, (0, 0, 0), (1, 1, 1))
    b.caption = r"corners: $4 \cdot 2 = 8$"
    cube(c)
    through(c, (0.5, 0, 0), (0.5, 1, 1))
    c.caption = r"edges: $6 \cdot 1 = 6$"

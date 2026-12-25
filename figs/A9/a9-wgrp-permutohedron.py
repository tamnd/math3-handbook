"""A9, Chapter 8, fig:wgrp-permutohedron. The orbit of a regular vector of A_3, the corners of a truncated octahedron.

The program uses the coordinates of D_3 with the base e_2 - e_3, e_1 - e_2, e_2 + e_3. It finds the orbit of
gamma = (2, 1, 0) by reflections, checks that it has 24 points, and that the 36 pairs at the smallest distance are the
pairs w(gamma), w s_i(gamma). It finds the 8 hexagons and the 6 squares and draws those that face the reader.
"""

import math
from itertools import combinations, permutations, product

from mhb.figlib import Camera, figure

SIMPLE = [(0, 1, -1), (1, -1, 0), (0, 1, 1)]
GAMMA = (2, 1, 0)


def dot3(u, v):
    return sum(x * y for x, y in zip(u, v))


def reflect(v, a):
    c = 2 * dot3(v, a) // dot3(a, a)
    return tuple(x - c * y for x, y in zip(v, a))


assert all(dot3(GAMMA, a) == 1 for a in SIMPLE)
ORBIT = [GAMMA]
for v in ORBIT:
    for a in SIMPLE:
        if reflect(v, a) not in ORBIT:
            ORBIT.append(reflect(v, a))
assert len(ORBIT) == 24
assert set(ORBIT) == {p for s, t in product((-1, 1), repeat=2) for p in permutations((2 * s, t, 0))}
EDGES = [(p, q) for p, q in combinations(ORBIT, 2) if math.dist(p, q) ** 2 < 2.5]
assert len(EDGES) == 36
NEAR = [reflect(GAMMA, a) for a in SIMPLE]
assert sorted(NEAR) == sorted(q if p == GAMMA else p for p, q in EDGES if GAMMA in (p, q))
FACES = []
for n in [tuple(2 * x for x in v) for v in ((1, 0, 0), (0, 1, 0), (0, 0, 1))] + [(1, s, t) for s in (1, -1) for t in (1, -1)]:
    for sign in (1, -1):
        m = tuple(sign * x for x in n)
        top = max(dot3(m, v) for v in ORBIT)
        FACES.append((m, [v for v in ORBIT if dot3(m, v) == top]))
assert sorted(len(f) for _, f in FACES) == [4] * 6 + [6] * 8

VIEW = (19, 18)
EYE = Camera(*VIEW).eye


def ring(face):
    """The corners of a face in the order of the boundary."""
    out = [face[0]]
    while len(out) < len(face):
        out.append(next(v for v in face if v not in out and math.dist(v, out[-1]) ** 2 < 2.5))
    return out


FRONT = [ring(f) for n, f in FACES if dot3(n, EYE) > 0]
SEEN = {frozenset(e) for f in FRONT for e in zip(f, f[1:] + f[:1])}
assert all(v in {p for f in FRONT for p in f} for v in [GAMMA] + NEAR)

ALT = ("A truncated octahedron, a solid with 8 hexagons and 6 squares. Its 24 corners are the points of the orbit of a "
       "regular vector gamma. Edges at the back are dashed. The corner gamma is in the accent color, and its three "
       "edges lead to the corners s_1 gamma, s_2 gamma and s_3 gamma.")


@figure("a9-wgrp-permutohedron", size=(3.6, 3.3), alt=ALT, view=VIEW)
def permutohedron(c):
    for p, q in EDGES:
        if frozenset((p, q)) not in SEEN:
            c.segment3(p, q, color="muted", width=0.5, dash="dashed")
    for f in FRONT:
        c.polygon3(f, fill="accent", k=0.93 if len(f) == 6 else 0.8, opacity=0.55, edge=None)
    for p, q in EDGES:
        if frozenset((p, q)) in SEEN:
            hot = GAMMA in (p, q)
            c.segment3(p, q, color="accent" if hot else "ink", width=1.5 if hot else 0.8)
    for v in ORBIT:
        if any(v in f for f in FRONT):
            c.point(v, r=1.6, color="accent" if v in [GAMMA] + NEAR else "ink")
    c.label(GAMMA, r"\gamma", pos=-35, color="accent", gap=4, halo=True)
    for i, v in enumerate(NEAR):
        c.label(v, rf"s_{i + 1}\gamma", pos=(150, 20, 210)[i], color="accent", gap=4, halo=True)

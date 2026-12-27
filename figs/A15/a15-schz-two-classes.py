"""A15, Chapter 3, fig:schz-two-classes. The orbits of a point stabilizer and of a line stabilizer of GL_3(2) on the Fano plane."""

import math
from itertools import combinations, product

from mhb.figlib import FULL, figure, tint

PTS = range(1, 8)
LINES = {frozenset((a, b, a ^ b)) for a, b in combinations(PTS, 2)}


def maps():
    for a, b, d in product(PTS, repeat=3):
        f = {k: (a if k & 1 else 0) ^ (b if k & 2 else 0) ^ (d if k & 4 else 0) for k in PTS}
        if len(set(f.values()) - {0}) == 7:
            yield f


G = list(maps())


def orbits(stab):
    return {frozenset(f[x] for f in stab) for x in PTS}


THICK = frozenset((1, 2, 3))
H = [f for f in G if f[7] == 7]
K = [f for f in G if frozenset(f[x] for x in THICK) == THICK]
assert len(G) == 168 and len(LINES) == 7 and len(H) == len(K) == 24
assert orbits(H) == {frozenset([7]), frozenset(range(1, 7))} and orbits(K) == {THICK, frozenset([4, 5, 6, 7])}
R = math.sqrt(3)
POS = {1: (-1, 0), 2: (1, 0), 4: (0, R), 3: (0, 0), 5: (-0.5, R / 2), 6: (0.5, R / 2), 7: (0, R / 3)}
CIRCLE = frozenset((3, 5, 6))
ALT = ("Two copies of the Fano plane: a triangle with its three corners, the middles of its sides and its center, three sides, three lines "
       "through the center, and a circle through the middles. Left: the center is a large filled point, and the six other points are hollow. "
       "Right: the lower side is thick. Its three points are filled, and the four other points are hollow.")


@figure("a15-schz-two-classes", size=(FULL, 2.4), alt=ALT)
def classes(c):
    for x0, full, line in ((0, {7}, None), (3.4, THICK, THICK)):
        p = {k: (x0 + x, y) for k, (x, y) in POS.items()}
        for ln in sorted(LINES - {CIRCLE}, key=lambda t: t == line):
            a, b = max(combinations(ln, 2), key=lambda t: math.dist(p[t[0]], p[t[1]]))
            c.segment(p[a], p[b], color="accent" if ln == line else "ink", width=2.8 if ln == line else 0.7)
        c.circle((x0, R / 3), R / 3, color="ink", width=0.7)
        for k in PTS:
            c.point(p[k], color="accent" if k in full else "ink", hollow=k not in full, r=4.6 if k in full else 3.6)

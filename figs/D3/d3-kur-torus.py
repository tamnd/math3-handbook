"""D3, Chapter 12, fig:kur-torus. K_7 on the torus, drawn on a square with opposite sides glued.

Vertex i sits at (i/7, 3i/7) modulo 1. Each vertex p has edges to p + d for the three directions d = (1, 3)/7,
(2, -1)/7 and (3, 2)/7, which lead to the vertices i + 1, i + 2 and i + 3. The method: the program draws, for every
copy of a vertex in a 3 x 3 block of squares, the three segments from it, and clips them to the unit square, so an
edge that leaves the square comes back on the opposite side. It checks that every pair of vertices is joined, that
the triangles (i, i + 1, i + 3) and (i, i + 2, i + 3) are 14 faces with the 21 edges each on two of them, and that
the counterclockwise order of the directions at a vertex is i + 1, i + 5, i + 4, i + 6, i + 2, i + 3, the rotation
system of cor:kur-k7-torus.
"""

import math
import os
import sys
from collections import Counter
from itertools import combinations

sys.path.insert(0, os.path.dirname(__file__))
from d3kit import key  # noqa: E402

from mhb.figlib import figure, style  # noqa: E402

DIRS = {1: (1, 3), 2: (2, -1), 3: (3, 2)}
for s, (x, y) in DIRS.items():
    assert (s - x) % 7 == 0 and (3 * s - y) % 7 == 0
EDGES = {key((i, (i + s) % 7)) for i in range(7) for s in DIRS}
assert EDGES == set(combinations(range(7), 2))
TRI = [(i, (i + 1) % 7, (i + 3) % 7) for i in range(7)] + [(i, (i + 2) % 7, (i + 3) % 7) for i in range(7)]
SIDES = Counter(key(e) for t in TRI for e in combinations(t, 2))
assert len(TRI) == 14 and set(SIDES) == EDGES and set(SIDES.values()) == {2}
STEP = {s: d for s, d in DIRS.items()} | {7 - s: (-d[0], -d[1]) for s, d in DIRS.items()}
ORDER = sorted(STEP, key=lambda s: math.atan2(STEP[s][1], STEP[s][0]) % (2 * math.pi))
k = ORDER.index(1)
assert ORDER[k:] + ORDER[:k] == [1, 5, 4, 6, 2, 3]


def clip(p, q):
    """The part of the segment pq inside the unit square (Liang and Barsky), or None."""
    t0, t1 = 0.0, 1.0
    dx, dy = q[0] - p[0], q[1] - p[1]
    for a, b in ((-dx, p[0]), (dx, 1 - p[0]), (-dy, p[1]), (dy, 1 - p[1])):
        if a == 0:
            if b < 0:
                return None
            continue
        t = b / a
        if a < 0:
            t0 = max(t0, t)
        else:
            t1 = min(t1, t)
    if t1 - t0 < 1e-9:
        return None
    return (p[0] + t0 * dx, p[1] + t0 * dy), (p[0] + t1 * dx, p[1] + t1 * dy)


COPIES = [((i + 7 * a) / 7, ((3 * i) % 7 + 7 * b) / 7, i) for i in range(7) for a in (-1, 0, 1) for b in (-1, 0, 1)]
INSIDE = [(x, y, i) for x, y, i in COPIES if -1e-9 <= x <= 1 + 1e-9 and -1e-9 <= y <= 1 + 1e-9]
assert len(INSIDE) == 10

ALT = ("A square whose opposite sides are glued, with arrows on the sides. Seven numbered dots 0 to 6 sit inside "
       "it, with 0 at the corners, and straight edges in three directions cut the square into triangles. Edges "
       "that leave the square come back on the opposite side. Every two numbers are joined.")


@figure("d3-kur-torus", size=(2.3, 2.3), alt=ALT)
def torus(c):
    corners = [(0, 0), (1, 0), (1, 1), (0, 1)]
    c.polygon(corners, color="muted", width=style.CTRL)
    for (x, y, _) in COPIES:
        for d in DIRS.values():
            s = clip((x, y), (x + d[0] / 7, y + d[1] / 7))
            if s:
                c.segment(*s, color="accent", width=style.VECTOR)
    for p, q, n in (((0.45, 0), (0.55, 0), 1), ((0.45, 1), (0.55, 1), 1), ((0, 0.45), (0, 0.55), 2),
                    ((1, 0.45), (1, 0.55), 2)):
        c.arrow(p, q, color="muted", width=style.VECTOR)
        if n == 2:
            c.arrow((p[0], p[1] - 0.05), (q[0], q[1] - 0.05), color="muted", width=style.VECTOR)
    for x, y, i in INSIDE:
        c.point((x, y), str(i), pos="below" if y < 1e-9 else 112, r=2.4, size="small")

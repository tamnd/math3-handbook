"""D15, Chapter 10, fig:cntg-k4. The 10 matchings of the complete graph K_4, in rows by size.

The program lists all sets of edges of K_4 and keeps those in which no two edges share a vertex. It checks that there
are 10 of them, and that 1 has no edge, 6 have one edge and 3 have two edges, as the opening of the chapter says. It
also checks that the 3 matchings with two edges are perfect: they cover all 4 vertices.
"""

import itertools

from mhb.figlib import FULL, figure, style

V = [1, 2, 3, 4]
E = list(itertools.combinations(V, 2))
assert len(E) == 6


def is_matching(es):
    seen = [v for e in es for v in e]
    return len(seen) == len(set(seen))


M = [es for k in range(len(E) + 1) for es in itertools.combinations(E, k) if is_matching(es)]
ROWS = [[m for m in M if len(m) == k] for k in range(3)]
assert len(M) == 10 and [len(r) for r in ROWS] == [1, 6, 3]
assert all(len(m) <= 2 for m in M)
assert all(sorted(v for e in m for v in e) == V for m in ROWS[2])

# The vertices on a square: 1 at the top left, 2 at the top right, 3 at the bottom right, 4 at the bottom left.
POS = {1: (0.0, 0.8), 2: (0.8, 0.8), 3: (0.8, 0.0), 4: (0.0, 0.0)}
STEP = 1.45
ROW_Y = [0.0, -1.55, -3.1]

ALT = ("Ten small drawings of the complete graph on four vertices, in three rows. In each drawing the four vertices "
       "sit at the corners of a square, numbered 1 at the top left, 2 at the top right, 3 at the bottom right and 4 "
       "at the bottom left, and all six edges are drawn as thin grey lines. The edges of the matching are drawn "
       "thick and in colour. The top row has one drawing with no thick edge, the empty matching. The middle row has "
       "six drawings, each with one thick edge: 12, 13, 14, 23, 24 and 34. The bottom row has three drawings, each "
       "with two thick edges that share no vertex: 12 with 34, 13 with 24, and 14 with 23.")


def small(c, at, m, numbers):
    ox, oy = at
    p = {v: (ox + x, oy + y) for v, (x, y) in POS.items()}
    for e in E:
        if e not in m:
            c.segment(p[e[0]], p[e[1]], color="light", width=style.CTRL)
    for e in m:
        c.segment(p[e[0]], p[e[1]], color="series1", width=2.0)
    for v in V:
        c.point(p[v], r=1.6)
        if numbers:
            ang = {1: 135, 2: 45, 3: -45, 4: -135}[v]
            c.text(p[v], str(v), pos=ang, size="scriptsize", gap=2.0)


@figure("d15-cntg-k4", size=(0.9 * FULL, 2.7), alt=ALT)
def draw(c):
    for k, row in enumerate(ROWS):
        width = (len(row) - 1) * STEP
        for i, m in enumerate(row):
            small(c, (i * STEP - width / 2 - 0.4, ROW_Y[k]), m, k == 0)
        c.text((-3 * STEP - 0.75, ROW_Y[k] + 0.4), f"{len(row)} with {k} edges" if k != 1 else "6 with 1 edge",
               pos="left", size="footnotesize")

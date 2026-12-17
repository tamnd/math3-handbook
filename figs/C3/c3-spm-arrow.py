"""C3, Chapter 8, fig:spm-arrow. The arrow matrix of order 8 with the dense row first and with the dense row last:
the patterns of L and the elimination trees.

With the dense row and column first, vertex 1 is joined to all others, its elimination joins every pair of the
rest, L is full with 36 nonzeros in its lower triangle, 21 of them fill, and the elimination tree is the path
1, 2, ..., 8. With the dense row last, L has the 15 nonzeros of the lower triangle of A and no fill, and the tree is
a star: 8 is the parent of every other vertex. The program checks both with elimination on the graph and with
Liu's algorithm."""

import math

from _spm import draw_graph, eliminate, etree, lower, matrix_squares
from mhb.figlib import WIDE, figure

N = 8
FIRST = {v: ({w for w in range(1, N)} if v == 0 else {0}) for v in range(N)}
LAST = {v: ({w for w in range(N - 1)} if v == N - 1 else {N - 1}) for v in range(N)}
E1, E2 = eliminate(FIRST), eliminate(LAST)
assert len(E1) == N * (N + 1) // 2 == 36 and len(E1 - lower(FIRST)) == 21
assert E2 == lower(LAST) and len(E2) == 15
P1, P2 = etree(FIRST), etree(LAST)
assert P1 == list(range(1, N)) + [-1] and P2 == [N - 1] * (N - 1) + [-1]

ALT = ("Two panels. In (a) the lower triangle of an 8 by 8 matrix is all filled: the first column and the "
       "diagonal are black and the other 21 squares are in the accent colour; beside it the elimination tree is a "
       "vertical path from 8 at the top down to 1. In (b) only the diagonal and the last row are black; beside it "
       "the tree is a star, with 8 in the middle and the vertices 1 to 7 on a circle around it.")


def panel(c, adj, ent, par, star):
    low = lower(adj)
    matrix_squares(c, N, {e: ("ink" if e in low else "accent") for e in ent})
    if star:
        r, cx, cy = 2.6, N + 3.6, N / 2 - 0.05
        pos = {v: (cx + r * math.cos(2 * math.pi * v / (N - 1)), cy + r * math.sin(2 * math.pi * v / (N - 1)))
               for v in range(N - 1)}
        pos[N - 1] = (cx, cy)
    else:
        pos = {v: (N + 1.0, N - 0.55 - (N - 1 - v)) for v in range(N)}
    tree = {v: set() for v in range(N)}
    for j, p in enumerate(par):
        if p >= 0:
            tree[j].add(p)
            tree[p].add(j)
    draw_graph(c, tree, pos)


@figure("c3-spm-arrow", size=(WIDE, 1.9), panels=2, share=False, alt=ALT)
def arrow(a, b):
    panel(a, FIRST, E1, P1, False)
    a.caption = "dense row first"
    panel(b, LAST, E2, P2, True)
    b.caption = "dense row last"

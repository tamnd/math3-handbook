"""D1, Chapter 13, fig:greedy-order. One graph, two orders, two greedy colorings.

The graph is the crown graph on eight vertices: a1, ..., a4 on top, b1, ..., b4 below, and ai joined to bj when
i != j. Under each vertex stands its place in the order. The method: the program runs the greedy algorithm of the
text in the order a1, b1, a2, b2, a3, b3, a4, b4, which uses 4 colors, and in the order a1, a2, a3, a4, b1, b2, b3,
b4, which uses 2, and checks that both colorings are proper.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from d1color import adjacency, greedy, proper, vertex  # noqa: E402

from mhb.figlib import FULL, figure  # noqa: E402

M = 4
A = [f"a{i}" for i in range(1, M + 1)]
B = [f"b{i}" for i in range(1, M + 1)]
EDGES = [(A[i], B[j]) for i in range(M) for j in range(M) if i != j]
ADJ = adjacency(A + B, EDGES)
BAD = [x for pair in zip(A, B) for x in pair]
GOOD = A + B
COLS = [greedy(ADJ, BAD), greedy(ADJ, GOOD)]
assert all(proper(EDGES, c) for c in COLS)
assert max(COLS[0].values()) == 4 and max(COLS[1].values()) == 2
assert all(COLS[0][A[i]] == COLS[0][B[i]] == i + 1 for i in range(M))

POS = {**{A[i]: (i * 0.9, 1.3) for i in range(M)}, **{B[i]: (i * 0.9, 0.0) for i in range(M)}}

ALT = ("Two copies of a graph with four vertices a1 to a4 in a top row and four vertices b1 to b4 in a bottom row; "
       "each a is joined to every b except the one below it. Left: in the order a1, b1, a2, b2, and so on, greedy "
       "gives ai and bi the color i, four colors in all. Right: in the order a1 to a4 and then b1 to b4, all a get "
       "color 1 and all b get color 2.")


@figure("d1-greedy-order", size=(FULL, 1.7), panels=2, alt=ALT)
def greedy_order(*panels):
    for c, col, order, cap in zip(panels, COLS, (BAD, GOOD),
                                  (r"order $a_1, b_1, a_2, b_2, \dots$: 4 colors",
                                   r"order $a_1, \dots, a_4, b_1, \dots, b_4$: 2 colors")):
        for u, v in EDGES:
            c.segment(POS[u], POS[v], color="ink", width=0.6)
        for v in A + B:
            vertex(c, POS[v], col[v], r=0.17)
            top = v.startswith("a")
            c.label(POS[v], f"{v[0]}_{v[1]}", pos="above" if top else "below", size="scriptsize", gap=7.5)
            c.label((POS[v][0] + 0.27, POS[v][1]), str(order.index(v) + 1), pos="right" if top else "right",
                    size="tiny", color="muted", gap=0.5)
        c.caption = cap

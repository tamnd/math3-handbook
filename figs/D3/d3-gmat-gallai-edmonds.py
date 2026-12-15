"""D3, Chapter 2, fig:gmat-gallai-edmonds. The Gallai-Edmonds decomposition of a graph with eleven vertices.

D holds the triangle d1 d2 d3 and the single vertices d4 and d5, A = {a1, a2}, and C is the 4-cycle c1 c2 c3 c4. The
method: the program computes D, A and C from their definitions, by brute force over the matchings of G - v for each
v, and checks them against the drawing. It also checks that A is a barrier: odd(G - A) - |A| = 3 - 2 = 1 = n - 2 nu.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from d3kit import adjacency, deficiency, edge, gallai_edmonds, nu, odd_count  # noqa: E402

from mhb.figlib import WIDE, figure, style  # noqa: E402

INSIDE = [("d_1", "d_2"), ("d_2", "d_3"), ("d_1", "d_3"), ("c_1", "c_2"), ("c_2", "c_3"), ("c_3", "c_4"),
          ("c_4", "c_1")]
CROSS = [("a_1", "d_1"), ("a_1", "d_4"), ("a_2", "d_4"), ("a_2", "d_5"), ("a_1", "c_1"), ("a_2", "c_4")]
V = ["d_1", "d_2", "d_3", "d_4", "d_5", "a_1", "a_2", "c_1", "c_2", "c_3", "c_4"]
ADJ = adjacency(V, INSIDE + CROSS)
D, A, C = gallai_edmonds(ADJ)
assert D == {"d_1", "d_2", "d_3", "d_4", "d_5"} and A == {"a_1", "a_2"} and C == {"c_1", "c_2", "c_3", "c_4"}
assert nu(ADJ) == 5 and deficiency(ADJ) == 1 == odd_count(ADJ, A) - len(A)

POS = {"d_1": (-1.6, 0.0), "d_2": (-2.2, -0.45), "d_3": (-1.6, -0.9), "d_4": (-0.6, -0.6), "d_5": (0.2, -0.6),
       "a_1": (-0.8, 0.6), "a_2": (0.2, 0.6), "c_1": (0.9, 1.0), "c_2": (1.6, 1.0), "c_3": (1.6, 0.3),
       "c_4": (0.9, 0.3)}
COLOR = {v: "series1" if v in D else "series2" if v in A else "series3" for v in V}

ALT = ("Eleven dots in three colors. In the first color, the set D: a triangle d1, d2, d3 and two single dots d4 "
       "and d5. In the second color, the set A: dots a1 and a2. In the third color, the set C: a square c1, c2, c3, "
       "c4. The dot a1 is joined to d1, d4 and c1; the dot a2 to d4, d5 and c4.")


@figure("d3-gmat-gallai-edmonds", size=(WIDE * 0.65, 1.9), alt=ALT)
def gallai_edmonds_fig(c):
    for u, v in CROSS:
        edge(c, POS[u], POS[v], color="muted")
    for u, v in INSIDE:
        edge(c, POS[u], POS[v], color=COLOR[u], width=style.CURVE)
    for v, p in POS.items():
        c.point(p, v, pos="auto", color=COLOR[v], r=2.4)
    c.text((-1.9, 0.45), "D", color="series1")
    c.text((-0.3, 1.0), "A", color="series2")
    c.text((2.0, 0.65), "C", color="series3")

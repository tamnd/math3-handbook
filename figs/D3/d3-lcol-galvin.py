"""D3, Chapter 7, fig:lcol-galvin. The orientation of the line graph of K_{3,3} in Galvin's proof, with a kernel.

The sides of K_{3,3} are x1, x2, x3 and y1, y2, y3, and the edge x_i y_j has the color c(i, j) = (i + j mod 3) + 1,
a Latin square. In panel (b) the edge x_i y_j is the dot in row i and column j. Two edges at the same x_i (a row)
get an arc from the smaller color to the larger, and two edges at the same y_j (a column) get an arc from the larger
color to the smaller. The method: the program checks that the coloring is proper, that each dot has out-degree 2 =
Δ - 1, that the dots of color 3 form a kernel, and that this kernel is the stable matching in which each x prefers
larger colors and each y smaller ones.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from d3kit import arc, ecolor  # noqa: E402
from lcolkit import dot  # noqa: E402

from mhb.figlib import WIDE, figure, style  # noqa: E402

CELLS = [(i, j) for i in range(3) for j in range(3)]
COL = {(i, j): (i + j) % 3 + 1 for i, j in CELLS}
assert all(len({COL[(i, j)] for j in range(3)}) == 3 and len({COL[(j, i)] for j in range(3)}) == 3 for i in range(3))
ARCS = []
for e in CELLS:
    for f in CELLS:
        if e != f and e[0] == f[0] and COL[e] < COL[f]:
            ARCS.append((e, f))
        if e != f and e[1] == f[1] and COL[e] > COL[f]:
            ARCS.append((e, f))
assert all(sum(1 for u, _ in ARCS if u == e) == 2 for e in CELLS)
K = {e for e in CELLS if COL[e] == 3}
assert not any(u in K and v in K for u, v in ARCS)
assert all(any(u == e and v in K for u, v in ARCS) for e in CELLS if e not in K)
# K is stable: no edge outside K is preferred by both ends to their edges in K.
for i, j in CELLS:
    if (i, j) not in K:
        kx = next(f for f in K if f[0] == i)
        ky = next(f for f in K if f[1] == j)
        assert COL[kx] > COL[(i, j)] or COL[ky] < COL[(i, j)]

PX = [(0.0, 0.8 - 0.8 * i) for i in range(3)]
PY = [(1.3, 0.8 - 0.8 * j) for j in range(3)]
PC = {(i, j): (0.85 * j, 0.85 - 0.85 * i) for i, j in CELLS}

ALT = ("Two panels. (a) The complete bipartite graph with x1, x2, x3 on the left and y1, y2, y3 on the right, its "
       "nine edges in three colors with three dash patterns. (b) Nine dots in three rows and three columns, one for "
       "each edge, each labelled with its color. In each row the arrows go from smaller to larger color, and in each "
       "column from larger to smaller; each dot has two arrows out. The three dots of color 3 are filled, and every "
       "other dot has an arrow to one of them.")


@figure("d3-lcol-galvin", size=(WIDE, 2.1), panels=2, alt=ALT)
def galvin(a, b):
    for i, j in CELLS:
        ecolor(a, PX[i], PY[j], COL[(i, j)])
    for i in range(3):
        dot(a, PX[i], label=f"x_{i + 1}", pos="left")
        dot(a, PY[i], label=f"y_{i + 1}", pos="right")
    for e, f in ARCS:
        far = abs(e[0] - f[0]) == 2 or abs(e[1] - f[1]) == 2
        if e[0] == f[0]:  # in a row: bend the long arcs above
            bend = (0.32 if f[1] > e[1] else -0.32) if far else 0.0
        else:
            bend = (-0.32 if f[0] > e[0] else 0.32) if far else 0.0
        arc(b, PC[e], PC[f], width=style.CTRL * 1.4, gap=0.12, bend=bend)
    for e, p in PC.items():
        dot(b, p, COL[e] if e in K else None, str(COL[e]), pos="below right", hollow=e not in K, size="small")
    a.caption = r"$K_{3,3}$ with a coloring"
    b.caption = r"$L(K_{3,3})$ oriented, a kernel"

"""D4, Chapter 5, fig:lll-dependency. A hypergraph on a 3 by 3 grid and the dependency graph of its events.

The vertices are the 9 points of a 3 by 3 grid, numbered 0, ..., 8 row by row. The 6 edges are the top row
E_1 = {0, 1, 2}, the bottom row E_2 = {6, 7, 8}, the left column E_3 = {0, 3, 6}, the right column E_4 = {2, 5, 8},
the diagonal E_5 = {0, 4, 8} and the middle row E_6 = {3, 4, 5}. A_i is the event that E_i is monochromatic in a
random 2-coloring. The method: the program joins A_i and A_j when E_i and E_j share a vertex, which gives a dependency
graph of events by lem:lll-variables. It checks that the degrees are 3, 3, 4, 4, 5, 3, so d = 5, and that the graph
is the complete bipartite graph between {A_1, A_2, A_6} and {A_3, A_4, A_5} with the two edges A_3 A_5 and A_4 A_5.
"""

import math

from mhb.figlib import FULL, figure, style

EDGES = [(0, 1, 2), (6, 7, 8), (0, 3, 6), (2, 5, 8), (0, 4, 8), (3, 4, 5)]
DEP = {(i, j) for i in range(6) for j in range(i + 1, 6) if set(EDGES[i]) & set(EDGES[j])}
DEG = [sum(1 for e in DEP if i in e) for i in range(6)]
assert DEG == [3, 3, 4, 4, 5, 3]
LEFT, RIGHT = (0, 5, 1), (2, 4, 3)
assert DEP == {tuple(sorted((a, b))) for a in LEFT for b in RIGHT} | {(2, 4), (3, 4)}


def grid(v):
    return (v % 3, -(v // 3))


def stadium(p, q, w, n=12):
    (x0, y0), (x1, y1) = p, q
    a = math.atan2(y1 - y0, x1 - x0)
    pts = [(x1 + w * math.cos(a - math.pi / 2 + math.pi * t / n), y1 + w * math.sin(a - math.pi / 2 + math.pi * t / n))
           for t in range(n + 1)]
    pts += [(x0 + w * math.cos(a + math.pi / 2 + math.pi * t / n), y0 + w * math.sin(a + math.pi / 2 + math.pi * t / n))
            for t in range(n + 1)]
    return pts


NODE = {i: (0.0, 2.0 - LEFT.index(i)) for i in LEFT} | {i: (1.6, 2.0 - RIGHT.index(i)) for i in RIGHT}
LABEL_AT = {0: (1, 0.3), 1: (1, -2.3), 2: (-0.36, -1.5), 3: (2.36, -1.5), 4: (0.72, -0.3), 5: (1.5, -0.68)}

ALT = ("(a) Nine dots in a 3 by 3 grid with six thin bands, each around three dots in a line: the top row, the "
       "bottom row, the middle row, the left column, the right column and one diagonal. (b) A graph on six nodes "
       "A_1 to A_6 in two columns. Every node of the left column, A_1, A_6 and A_2, is joined to every node of the "
       "right column, A_3, A_5 and A_4, and A_5 is also joined to A_3 and A_4. A_5 has five neighbors.")


@figure("d4-lll-dependency", size=(FULL, 2.2), panels=2, share=False, ratios=(1.2, 1), alt=ALT)
def dependency(a, b):
    for i, e in enumerate(EDGES):
        a.path(stadium(grid(e[0]), grid(e[2]), 0.17), color="muted", width=style.CTRL, closed=True)
        a.label(LABEL_AT[i], f"E_{{{i + 1}}}", pos="center", size="footnotesize")
    for v in range(9):
        a.point(grid(v), r=2.0)
    a.caption = r"the edges $E_1, \dots, E_6$"
    for i, j in sorted(DEP):
        b.segment(NODE[i], NODE[j], color="muted", width=style.VECTOR)
    for i, p in NODE.items():
        b.point(p, f"A_{{{i + 1}}}", pos="left" if i in LEFT else "right", r=2.2,
                color="accent" if i == 4 else "ink")
    b.caption = "the dependency graph"

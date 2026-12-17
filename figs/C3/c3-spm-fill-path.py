"""C3, Chapter 8, fig:spm-fill-path. A fill path of the example of fig:spm-graph and the pattern of its factor.

The program eliminates the vertices in the order 1, ..., 8 and finds 7 fill entries of L: (5, 2), (5, 3), (8, 2),
(8, 3), (8, 4), (8, 5) and (8, 6). It checks the fill path theorem on every pair i > j: l_ij is nonzero exactly
when a path from i to j has all its inner vertices below j. The path 8, 1, 2, 3, 4 shows the entry (8, 4); no
such path joins 7 and 5, and l_75 = 0."""

from _spm import draw_graph, eliminate, lower, matrix_squares, oct_graph, oct_pos
from mhb.figlib import WIDE, figure

G = oct_graph()
N = 8
POS = {v: oct_pos(v) for v in range(N)}
ENT = eliminate(G)
LOW = lower(G)
FILL = ENT - LOW
assert sorted((i + 1, j + 1) for i, j in FILL) == [(5, 2), (5, 3), (8, 2), (8, 3), (8, 4), (8, 5), (8, 6)]


def reach(i, j):
    """Is there a path from i to j whose inner vertices are all below j?"""
    seen, stack = {i}, [i]
    while stack:
        v = stack.pop()
        for w in G[v]:
            if w == j:
                return True
            if w < j and w not in seen:
                seen.add(w)
                stack.append(w)
    return False


assert all(((i, j) in ENT) == reach(i, j) for i in range(N) for j in range(i))
PATH = [7, 0, 1, 2, 3]
assert all(PATH[t + 1] in G[PATH[t]] for t in range(4)) and max(PATH[1:-1]) < 3
assert (7, 3) in FILL and (6, 4) not in ENT and not reach(6, 4)
HI = {(min(a, b), max(a, b)) for a, b in zip(PATH, PATH[1:])}
COL = {e: "ink" for e in LOW} | {e: "accent" for e in FILL}

ALT = ("Left: the circle of eight numbered vertices, with the path from 8 through 1, 2 and 3 to 4 drawn thick in "
       "the accent colour. Right: the lower triangle of the factor L as squares; the entries of A are black and "
       "the seven fill entries are in the accent colour, among them the entry in row 8 and column 4, which has a "
       "frame.")


@figure("c3-spm-fill-path", size=(WIDE, 1.9), panels=2, share=False, alt=ALT)
def fill_path(a, b):
    draw_graph(a, G, POS, hi=HI, hv={7, 3})
    a.caption = "the path $8, 1, 2, 3, 4$"
    matrix_squares(b, N, COL, frame={(7, 3)})
    b.caption = "the pattern of $L$"

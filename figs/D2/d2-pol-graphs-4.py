"""D2, Chapter 10, fig:pol-graphs-4. The 11 graphs on 4 vertices up to isomorphism, by the number of edges.

The method: the program reduces each of the 64 graphs on the vertices 0, 1, 2, 3 to its least edge set over the 24
relabellings, checks that there are 11 classes with 1, 1, 2, 3, 2, 1, 1 of them for 0 to 6 edges, and checks that
the drawn graphs lie in 11 different classes. The vertices sit at the corners of a square.
"""

from itertools import combinations, permutations

from mhb.figlib import FULL, figure, style

PAIRS = list(combinations(range(4), 2))


def canon(es):
    return min(tuple(sorted(tuple(sorted((p[a], p[b]))) for a, b in es)) for p in permutations(range(4)))


ALLG = [frozenset(s) for k in range(7) for s in combinations(PAIRS, k)]
CLASSES = {canon(g) for g in ALLG}
assert len(CLASSES) == 11
assert [sum(1 for g in CLASSES if len(g) == k) for k in range(7)] == [1, 1, 2, 3, 2, 1, 1]

# vertices 0, 1, 2, 3 at the corners, counterclockwise from the lower left
COLUMNS = [
    [[]],
    [[(0, 1)]],
    [[(0, 1), (2, 3)], [(0, 1), (1, 2)]],
    [[(0, 1), (1, 2), (0, 2)], [(0, 1), (1, 2), (2, 3)], [(0, 1), (0, 2), (0, 3)]],
    [[(0, 1), (1, 2), (2, 3), (3, 0)], [(0, 1), (1, 2), (0, 2), (2, 3)]],
    [[(0, 1), (1, 2), (2, 3), (3, 0), (0, 2)]],
    [PAIRS],
]
assert len({canon(g) for col in COLUMNS for g in col}) == 11
assert [len(col) for col in COLUMNS] == [1, 1, 2, 3, 2, 1, 1]
assert all(len(g) == k for k, col in enumerate(COLUMNS) for g in col)
V = [(0, 0), (1, 0), (1, 1), (0, 1)]

ALT = ("Seven columns of small graphs on four vertices at the corners of a square, for 0 to 6 edges. The columns "
       "hold 1, 1, 2, 3, 2, 1 and 1 graphs, and the number of edges is written above each column. The middle "
       "column, with 3 edges, is coloured and holds the triangle with an isolated vertex, the path through all four "
       "vertices and the star.")


@figure("d2-pol-graphs-4", size=(FULL, 2.6), alt=ALT)
def graphs(c):
    for k, col in enumerate(COLUMNS):
        x0 = 1.9 * k
        colour = "series1" if k == 3 else "ink"
        c.label((x0 + 0.5, 1.6), str(k), pos="center", size="footnotesize", color=colour)
        for j, es in enumerate(col):
            y0 = -1.7 * j
            for a, b in es:
                p, q = V[a], V[b]
                c.segment((x0 + p[0], y0 + p[1]), (x0 + q[0], y0 + q[1]), color=colour, width=style.VECTOR)
            for p in V:
                c.point((x0 + p[0], y0 + p[1]), color=colour, r=1.8)

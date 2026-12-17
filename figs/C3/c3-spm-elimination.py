"""C3, Chapter 8, fig:spm-elimination. The elimination graphs of the example of fig:spm-graph after the removal of
the vertices 1, 2 and 3.

Each step removes a vertex and joins all its neighbours. The program follows the three steps and checks the fill
edges: {2, 5} and {2, 8} and {5, 8} after vertex 1, then {3, 5} and {3, 8} after vertex 2, then {4, 8} after vertex
3, six in all. It also checks that these are the fill entries of the factor in the order 1, ..., 8, except
(8, 6), which the step at vertex 5 makes."""

from _spm import draw_graph, eliminate, lower, oct_graph, oct_pos
from mhb.figlib import FULL, figure

G0 = oct_graph()
N = 8
POS = {v: oct_pos(v) for v in range(N)}

STEPS = []
g = {v: set(s) for v, s in G0.items()}
fill = set()
for v in range(3):
    nb = g[v]
    for a in nb:
        for b in nb:
            if a < b and b not in g[a]:
                fill.add((a, b))
    for a in nb:
        g[a] |= nb - {a}
        g[a].discard(v)
    g[v] = set()
    STEPS.append(({u: set(s) for u, s in g.items()}, set(fill), v))
assert STEPS[0][1] == {(1, 4), (1, 7), (4, 7)}
assert STEPS[1][1] - STEPS[0][1] == {(2, 4), (2, 7)}
assert STEPS[2][1] - STEPS[1][1] == {(3, 7)} and len(fill) == 6
F = {(j, i) for (i, j) in eliminate(G0) - lower(G0)}
assert fill < F and F - fill == {(5, 7)}

ALT = ("Three copies of the circle of eight numbered vertices. In each copy the removed vertices are light. In "
       "the first, vertex 1 is removed and the dashed edges 2-5, 2-8 and 5-8 are new. In the second, vertex 2 is "
       "also removed and 3-5, 3-8 are new. In the third, vertex 3 is also removed and 4-8 is new; the remaining "
       "graph on 4 to 8 has six dashed fill edges drawn among its edges.")


@figure("c3-spm-elimination", size=(FULL, 1.75), panels=3, alt=ALT)
def elimination(a, b, c):
    for cv, (g, f, v) in zip((a, b, c), STEPS):
        draw_graph(cv, g, POS, gone=set(range(v + 1)), dashed=f)
        cv.caption = f"after vertex {v + 1}"

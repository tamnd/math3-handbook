"""F8, Chapter 9, fig:frai-steps. The first steps of the construction of a Fraisse limit for the finite graphs.

Each step solves one task: the new vertex is joined to the vertices of a set U and to no vertex of a set V of old
vertices. The program builds the chain D_0, D_1, D_2, D_3 from the tasks, and checks that each graph is an induced
subgraph of the next and that the new vertex has the neighbors that its task asks for.
"""

from mhb.figlib import FULL, figure

TASKS = [({0}, set()), (set(), {0, 1}), ({1, 2}, {0})]   # (U, V) for the vertices 1, 2, 3
CHAIN = [(1, set())]                                     # (number of vertices, edges)
for k, (u, v) in enumerate(TASKS, start=1):
    n, e = CHAIN[-1]
    assert u | v <= set(range(n)) and not u & v
    CHAIN.append((n + 1, e | {(x, k) for x in u}))
for (n, e), (m, f) in zip(CHAIN, CHAIN[1:]):
    assert m == n + 1 and {p for p in f if max(p) < n} == e       # the old graph is an induced subgraph
for k, (u, v) in enumerate(TASKS, start=1):
    nb = {min(p) for p in CHAIN[k][1] if max(p) == k}
    assert u <= nb and not v & nb

AT = {0: (0, 0), 1: (1, 0), 2: (0.5, 0.85), 3: (1.5, 0.85)}
ALT = ("Four small graphs in a row, marked D_0, D_1, D_2 and D_3. D_0 is the vertex 0. D_1 adds the vertex 1 joined "
       "to 0. D_2 adds the vertex 2 with no edge. D_3 adds the vertex 3 joined to 1 and 2 and not to 0. In D_1, D_2 "
       "and D_3 the new vertex and its edges are in the accent colour.")


@figure("f8-frai-steps", size=(FULL * 0.95, 1.5), alt=ALT)
def steps(c):
    dx = 2.9
    for s, (n, e) in enumerate(CHAIN):
        ox = dx * s
        for i, j in sorted(e):
            new = j == n - 1 and s > 0
            c.segment((ox + AT[i][0], AT[i][1]), (ox + AT[j][0], AT[j][1]), color="accent" if new else "ink",
                      width=1.0 if new else 0.7)
        for x in range(n):
            new = x == n - 1 and s > 0
            p = (ox + AT[x][0], AT[x][1])
            c.point(p, r=2.2, color="accent" if new else "ink")
            c.label(p, str(x), pos="below left" if x in (0, 2) else "below right", size="footnotesize", gap=3)
        c.label((ox + 0.75, -0.55), rf"\mathfrak{{D}}_{s}", pos="below", size="small", gap=2)
        if s < len(CHAIN) - 1:
            c.arrow((ox + 1.85, 0.42), (ox + 2.6, 0.42), color="muted", width=0.6)

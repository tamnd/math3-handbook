"""G17, Chapter 11, fig:spcc-salvetti.

The link of the vertex of the Salvetti complex for the path with the vertices a, b, c, d. The program makes the edges from
the edges of the graph, and it checks the numbers of the caption and that the drawing has no crossings.
"""

import itertools

from mhb.figlib import WIDE, figure

GRAPH = ["ab", "bc", "cd"]
PLACE = {"b+": (0.0, 1.45), "b-": (0.0, -1.45), "a-": (-2.7, 0.0), "a+": (-1.25, 0.0), "c+": (0.85, 0.0),
         "c-": (3.4, 0.0), "d+": (2.1, 0.38), "d-": (2.1, -0.38)}
SIDE = {"b+": "above", "b-": "below", "a-": "left", "a+": "right", "c+": "left", "c-": "right", "d+": "below",
        "d-": "above"}
LINK = {g: [(g[0] + s, g[1] + t) for s in "+-" for t in "+-"] for g in GRAPH}
EDGES = [e for g in GRAPH for e in LINK[g]]
JOINED = {frozenset(e) for e in EDGES}
assert len(PLACE) == 8 and len(JOINED) == 12
assert not any(all(frozenset(p) in JOINED for p in itertools.combinations(t, 2)) for t in itertools.combinations(PLACE, 3))


def turn(p, q, r):
    return (q[0] - p[0]) * (r[1] - p[1]) - (q[1] - p[1]) * (r[0] - p[0])


for (p, q), (r, s) in itertools.combinations(EDGES, 2):
    if len({p, q, r, s}) == 4:
        w = [PLACE[x] for x in (p, q, r, s)]
        assert turn(*w[:3]) * turn(w[0], w[1], w[3]) >= 0 or turn(w[2], w[3], w[0]) * turn(w[2], w[3], w[1]) >= 0
ALT = ("A graph with eight vertices, named a, b, c, d with an upper sign plus or minus. The two vertices of a are joined to "
       "the two vertices of b, those of b to those of c, and those of c to those of d. Each of the three pairs gives a loop "
       "with four edges in its own colour. The graph contains no triangle.")


@figure("g17-spcc-salvetti", size=(WIDE, 2.35), alt=ALT)
def salvetti(c):
    c.view(-3.2, 3.9, -1.85, 1.85)
    for g, color in zip(GRAPH, ("series1", "series2", "series3")):
        for p, q in LINK[g]:
            c.path([PLACE[p], PLACE[q]], color=color, width=1.5)
    for x, p in PLACE.items():
        c.point(p, f"{x[0]}^{{{x[1]}}}", pos=SIDE[x], r=2.2)

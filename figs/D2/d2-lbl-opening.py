"""D2, Chapter 8, fig:lbl-opening. The 38 connected graphs on the labels 1 to 4, grouped by shape.

The method: the program runs through the 64 subsets of the 6 edges of the complete graph on [4], keeps the connected
ones, and sorts them into six shapes by the number of edges and the sorted degrees. It checks the counts 12, 4, 3, 12,
6, 1 and their sum 38, and checks for each shape that 24 divided by the order of its group of symmetries (found by
running through the 24 permutations of [4]) is its count. Vertex 1 is at the top left, and 2, 3, 4 follow in the
order of the clock.
"""

from itertools import combinations, permutations

from mhb.figlib import FULL, figure, style

V = [1, 2, 3, 4]
EDGES = list(combinations(V, 2))


def connected(es):
    seen, todo = {1}, [1]
    while todo:
        u = todo.pop()
        for a, b in es:
            for p, q in ((a, b), (b, a)):
                if p == u and q not in seen:
                    seen.add(q)
                    todo.append(q)
    return len(seen) == 4


def shape(es):
    deg = sorted(sum(v in e for e in es) for v in V)
    return {(3, (1, 1, 2, 2)): "path", (3, (1, 1, 1, 3)): "star", (4, (2, 2, 2, 2)): "cycle",
            (4, (1, 2, 2, 3)): "tail", (5, (2, 2, 3, 3)): "chord", (6, (3, 3, 3, 3)): "complete"}[(len(es), tuple(deg))]


GRAPHS = [es for m in range(7) for es in combinations(EDGES, m) if connected(es)]
assert len(GRAPHS) == 38
GROUPS = {s: [es for es in GRAPHS if shape(es) == s] for s in ["path", "star", "cycle", "tail", "chord", "complete"]}
assert [len(g) for g in GROUPS.values()] == [12, 4, 3, 12, 6, 1]
for g in GROUPS.values():
    es = {frozenset(e) for e in g[0]}
    sym = sum(1 for p in permutations(V) if {frozenset((p[a - 1], p[b - 1])) for a, b in es} == es)
    assert 24 // sym == len(g)

COLOUR = {"path": "series1", "star": "series2", "cycle": "series3", "tail": "series4", "chord": "series5",
          "complete": "ink"}
NAME = {"path": "12 paths", "star": "4 stars", "cycle": "3 cycles", "tail": "12 triangles with a tail",
        "chord": "6 cycles with a chord", "complete": "1 complete"}
POS = {1: (0, 0.6), 2: (0.6, 0.6), 3: (0.6, 0), 4: (0, 0)}
STEP = 0.98
ROWS = [["path"], ["tail"], ["star", "cycle", "chord", "complete"]]

ALT = ("Thirty-eight small drawings of graphs on four vertices placed at the corners of a square, with vertex 1 at "
       "the top left and 2, 3, 4 going clockwise. The first row has the 12 paths, the second row the 12 triangles with "
       "a tail, and the third row the 4 stars, the 3 four-cycles, the 6 four-cycles with one chord and the complete "
       "graph. Each shape has its own colour.")


@figure("d2-lbl-opening", size=(FULL, 2.0), alt=ALT)
def opening(c):
    for r, row in enumerate(ROWS):
        y0 = -r * 1.25
        x = 0.0
        for s in row:
            c.text((x + (len(GROUPS[s]) * STEP - 0.38) / 2, y0 + 0.88), NAME[s], size="scriptsize", color="muted")
            for es in GROUPS[s]:
                for a, b in es:
                    p, q = POS[a], POS[b]
                    c.segment((x + p[0], y0 + p[1]), (x + q[0], y0 + q[1]), color=COLOUR[s], width=style.VECTOR)
                for v in V:
                    c.point((x + POS[v][0], y0 + POS[v][1]), color="ink", r=1.3)
                x += STEP
            x += 0.3

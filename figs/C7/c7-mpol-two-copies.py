"""C7, Chapter 6, fig:mpol-two-copies. Two copies of a graph, and a perfect matching from a matching.

The program checks that the matching, its copy and the edges of the free vertices cover each vertex exactly once."""

from mhb.figlib import WIDE, figure

AT = {1: (0, 0), 2: (1.35, 0.45), 3: (0.15, 1.15), 4: (1.5, 1.7), 5: (0.5, 2.3)}
EDGES = [(1, 2), (1, 3), (2, 3), (2, 4), (3, 4), (3, 5), (4, 5)]
M = [(1, 2), (3, 4)]
STEP = 4.0
FREE = [v for v in AT if all(v not in e for e in M)]
COVER = [(v, k) for e in M for v in e for k in (0, 1)] + [(v, k) for v in FREE for k in (0, 1)]
assert set(M) <= set(EDGES) and FREE == [5] and len(COVER) == len(set(COVER)) == 10

ALT = ("Two equal graphs next to each other, each with five vertices and seven edges. A horizontal dashed line joins each vertex to its "
       "copy. In each graph the edges 12 and 34 are thick, and the line between the two copies of the vertex 5 at the top is thick "
       "too.")


@figure("c7-mpol-two-copies", size=(WIDE, 1.95), alt=ALT)
def copies(c):
    c.view(-0.5, 6.1, -0.45, 2.75)
    for v, p in AT.items():
        q = (p[0] + STEP, p[1])
        if v in FREE:
            c.segment(p, q, color="accent", width=2.6)
        else:
            c.segment(p, q, color="muted", width=0.8, dash="dashed")
    for k in (0, 1):
        for e in EDGES:
            p, q = [(AT[v][0] + k * STEP, AT[v][1]) for v in e]
            on = e in M
            c.segment(p, q, color="accent" if on else "ink", width=2.6 if on else 0.8)
        for v, p in AT.items():
            side = "above" if v == 5 else ("below" if v == 1 else ("above right" if v in (2, 4) else "left"))
            if v == 3:
                side = "above left"
            c.point((p[0] + k * STEP, p[1]), f"{v}" + ("'" if k else ""), pos=side, r=2.2, size="footnotesize")

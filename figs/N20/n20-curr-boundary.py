"""N20, Chapter 8, fig:curr-boundary. Two triangles whose common edge cancels, and three triangles whose common edge counts three times.

The program computes both boundaries as integer chains on the edges.
"""

import numpy as np

from mhb.figlib import FULL, figure


def boundary(chain):
    out = {}
    for (p, q, r), z in chain:
        for a, b, s in ((q, r, 1), (p, r, -1), (p, q, 1)):
            key, s = ((a, b), s) if a < b else ((b, a), -s)
            out[key] = out.get(key, 0) + s * z
    return {k: v for k, v in out.items() if v}


one_b = boundary([(("p", "q", "r1"), 1), (("p", "q", "r2"), -1)])
assert one_b == {("q", "r1"): 1, ("p", "r1"): -1, ("q", "r2"): -1, ("p", "r2"): 1}
assert boundary([(("p", "q", r), 1) for r in ("r1", "r2", "r3")])[("p", "q")] == 3
P, Q, R1, R2 = (np.array(v, float) for v in ((0, -0.85), (0, 0.85), (-1.15, -0.1), (1.15, 0.15)))
P3, Q3 = np.array((0, -0.85)), np.array((0, 0.85))
S = [np.array(v, float) for v in ((-1.2, 0.3), (0.75, -0.62), (1.2, 0.5))]
ALT = ("Two panels. (a) Two shaded triangles on the two sides of a common vertical edge. Arrows run counterclockwise around both; on "
       "the common edge two arrows point in opposite directions. (b) Three shaded triangles in space with a common edge from p to "
       "q. The edge is thick, with an arrow from p to q and the number three.")


def run(c, a, b, color, at=0.55, width=1.2):
    c.segment(a, b, color=color, width=width)
    c.arrow(a + (at - 0.06) * (b - a), a + at * (b - a), color=color, width=width)


@figure("n20-curr-boundary", size=(FULL * 0.95, 2.35), panels=2, share=False, ratios=[1, 1], alt=ALT)
def draw(one, two):
    one.region([P, Q, R1], color="series1", k=0.8)
    one.region([P, Q, R2], color="series2", k=0.8)
    for a, b, col in ((Q, R1, "series1"), (R1, P, "series1"), (P, R2, "series2"), (R2, Q, "series2")):
        run(one, a, b, col)
    one.segment(P, Q, color="muted", width=0.8, dash="dashed")
    e = np.array((0.09, 0))
    one.arrow(P * 0.4 - e, Q * 0.4 - e, color="series1", width=1.1)
    one.arrow(Q * 0.4 + e, P * 0.4 + e, color="series2", width=1.1)
    one.label(P, "p", pos="below", gap=3)
    one.label(Q, "q", pos="above", gap=3)
    one.label(R1, "r_1", pos="left", gap=3)
    one.label(R2, "r_2", pos="right", gap=3)
    two.region([P3, Q3, S[2]], color="series2", k=0.6)
    two.region([P3, Q3, S[1]], color="series3", k=0.8)
    two.region([P3, Q3, S[0]], color="series1", k=0.8)
    for s in S:
        two.path([P3, s, Q3], color="muted", width=0.8)
    run(two, P3, Q3, "ink", at=0.6, width=2.4)
    two.label((0, 0.12), "3", pos="left", gap=5)
    two.label(P3, "p", pos="below", gap=3)
    two.label(Q3, "q", pos="above", gap=3)
    for i, (s, pos) in enumerate(zip(S, ("left", "below right", "right"))):
        two.label(s, f"r_{i + 1}", pos=pos, gap=3)

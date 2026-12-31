"""D15, Chapter 8, fig:alll-sink-free. An orientation of K_4 with a sink, and a sink-free one.

The program lists the 64 orientations of K_4 and checks that 32 are sink-free and that each vertex is the only sink
in 8 of them (ex:alll-k4). It checks that the left orientation has the single sink 3 and that the right one, which
turns the edge between 2 and 3 around, has no sink.
"""

import math

from mhb.figlib import FULL, figure, style

EDGES = [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)]


def sinks(arcs):
    """The sinks of a list of arcs (tail, head) on the vertices 0, ..., 3."""
    out = {v: 0 for v in range(4)}
    for a, _ in arcs:
        out[a] += 1
    return [v for v in range(4) if out[v] == 0]


ZERO, ONLY = 0, [0, 0, 0, 0]
for s in range(64):
    arcs = [(u, v) if (s >> i) & 1 == 0 else (v, u) for i, (u, v) in enumerate(EDGES)]
    k = sinks(arcs)
    ZERO += not k
    if len(k) == 1:
        ONLY[k[0]] += 1
assert ZERO == 32 and ONLY == [8, 8, 8, 8]

LEFT = [(0, 1), (1, 2), (2, 0), (0, 3), (1, 3), (2, 3)]
RIGHT = [(0, 1), (1, 2), (2, 0), (0, 3), (1, 3), (3, 2)]
assert sinks(LEFT) == [3] and sinks(RIGHT) == []

ALT = ("Two drawings of the complete graph on four vertices. In each, the vertices 0, 1 and 2 form a triangle, with "
       "0 at the top, 1 at the bottom left and 2 at the bottom right, and the vertex 3 is in the centre. The triangle "
       "is oriented 0 to 1, 1 to 2 and 2 to 0 in both drawings. On the left, all three edges at the centre point to "
       "3, which is drawn as a ring because it is a sink. On the right, the edge between 2 and 3 points from 3 to 2, "
       "and no vertex is a sink.")

POS = {0: (0.0, 1.0), 1: (-0.866, -0.5), 2: (0.866, -0.5), 3: (0.0, 0.0)}


def arc(c, a, b, color):
    p, q = POS[a], POS[b]
    d = math.dist(p, q)
    u = ((q[0] - p[0]) / d, (q[1] - p[1]) / d)
    s = 0.09
    c.arrow((p[0] + s * u[0], p[1] + s * u[1]), (q[0] - s * u[0], q[1] - s * u[1]), color=color,
            width=style.CURVE)


def panel(c, arcs, title):
    for a, b in arcs:
        arc(c, a, b, "series2" if (a, b) == (3, 2) else "ink")
    k = sinks(arcs)
    for v, p in POS.items():
        ang = {0: 90, 1: 210, 2: -30, 3: -90}[v]
        if v in k:
            c.point(p, r=3.2, hollow=True, color="series1")
        else:
            c.point(p, r=2.0)
        c.label(p, str(v), pos=ang, size="footnotesize", gap=4.5)
    c.text((0.0, -0.95), title, size="footnotesize")


@figure("d15-alll-sink-free", size=(0.7 * FULL, 1.9), panels=2, alt=ALT)
def draw(a, b):
    panel(a, LEFT, "the vertex 3 is a sink")
    panel(b, RIGHT, "no sink")

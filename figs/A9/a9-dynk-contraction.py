"""A9, Chapter 9, fig:dynk-contraction. A chain of single edges shrinks to one vertex (rule 5).

The program computes with the inner products of the graph on the left. It checks that v = v_1 + v_2 + v_3 has length 1 and
that its inner products with a, b, c and d are -1/2, so v has one edge to each of them.
"""

import math

from mhb.figlib import FULL, figure, tint


def link(c, p, q, lines=1, color="ink", arrow=True, gap=0.13, width=0.8):
    """The edge from p to q. Two or three lines get an arrow head in the middle that points from p to q."""
    d = math.dist(p, q)
    u = ((q[0] - p[0]) / d, (q[1] - p[1]) / d)
    for k in range(lines):
        t = (k - (lines - 1) / 2) * gap
        c.segment((p[0] - t * u[1], p[1] + t * u[0]), (q[0] - t * u[1], q[1] + t * u[0]), color=color, width=width)
    if lines > 1 and arrow:
        m = ((p[0] + q[0]) / 2, (p[1] + q[1]) / 2)
        for s in (1, -1):
            back = (m[0] - 0.7 * gap * u[0] - s * 1.6 * gap * u[1], m[1] - 0.7 * gap * u[1] + s * 1.6 * gap * u[0])
            c.segment((m[0] + 0.9 * gap * u[0], m[1] + 0.9 * gap * u[1]), back, color=color, width=width)


LEFT = {"v1": (0, 0), "v2": (1, 0), "v3": (2, 0), "a": (-0.75, 0.75), "b": (-0.75, -0.75), "c": (2.75, 0.75),
        "d": (2.75, -0.75)}
EDGES = [("a", "v1"), ("b", "v1"), ("c", "v3"), ("d", "v3")]
CHAIN = [("v1", "v2"), ("v2", "v3")]


def inner(p, q):
    return 1.0 if p == q else -0.5 if (p, q) in EDGES + CHAIN or (q, p) in EDGES + CHAIN else 0.0


V = ("v1", "v2", "v3")
assert sum(inner(p, q) for p in V for q in V) == 1
assert all(sum(inner(p, u) for p in V) == -0.5 for u in "abcd")
RIGHT = {"v": (6.4, 0), "a": (5.55, 0.75), "b": (5.55, -0.75), "c": (7.25, 0.75), "d": (7.25, -0.75)}

ALT = ("Left: a chain of three vertices v_1, v_2, v_3 in color. The vertices a and b are joined to v_1, and c and d are "
       "joined to v_3. An arrow leads to the right. Right: one vertex v in color, joined to a, b, c and d.")


@figure("a9-dynk-contraction", size=(5.0, 1.75), alt=ALT)
def contraction(c):
    c.view(-1.3, 7.85, -1.25, 1.35)
    c.rounded_rect(-0.32, -0.32, 2.32, 0.32, 0.32, color="muted", width=0.5, dash="dashed", fill=tint("accent", 0.9))
    for p, q in EDGES:
        link(c, LEFT[p], LEFT[q])
        link(c, RIGHT[p], RIGHT["v"])
    for p, q in CHAIN:
        link(c, LEFT[p], LEFT[q], color="accent", width=1.4)
    c.arrow((3.6, 0), (4.7, 0), color="muted", width=0.9)
    for k, p in LEFT.items():
        if k in V:
            c.point(p, r=2.6, color="accent")
            c.label((p[0], 0.32), f"v_{k[1]}", pos=90, color="accent", size="footnotesize", gap=1.5)
        else:
            c.point(p, k, pos=180 if k in "ab" else 0, hollow=True, r=2.6)
    for k, p in RIGHT.items():
        if k == "v":
            c.point(p, k, pos=90, r=2.6, color="accent")
        else:
            c.point(p, k, pos=180 if k in "ab" else 0, hollow=True, r=2.6)

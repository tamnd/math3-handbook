r"""G17, Chapter 6, fig:bsth-graph.

The graph of groups of ex:bsth-graph with three vertices and four edges.
"""

import math

from mhb.figlib import figure

X, Y, Z = (-1.7, 0.0), (0.0, 1.05), (1.7, 0.0)
ORDER = {"x": 4, "y": 6, "z": 3}
EDGES = {"e_1": ("x", "y", 2), "e_2": ("y", "z", 3), "e_3": ("x", "z", 1), "e_4": ("x", "x", 2)}
assert all(ORDER[u] % n == 0 and ORDER[v] % n == 0 for u, v, n in EDGES.values())

ALT = ("Three vertices with the groups of order 4, 6 and 3. Thick arrows lead from the first to the second and from "
       "the second to the third. A thin arrow leads from the first to the third, and a thin loop starts and ends at "
       "the first. The edges carry groups too: the first thick arrow and the loop have the order 2, the second thick "
       "arrow has the order 3, and the thin arrow has the trivial group 1.")


@figure("g17-bsth-graph", size=(4.0, 1.75), alt=ALT)
def graph(c):
    c.view(-3.3, 2.7, -0.75, 1.6)

    def edge(p, q, color, width):
        mid = (p[0] + 0.55 * (q[0] - p[0]), p[1] + 0.55 * (q[1] - p[1]))
        c.path([p, q], color=color, width=width)
        c.path([p, mid], color=color, width=width, arrow="->")
        return ((p[0] + q[0]) / 2, (p[1] + q[1]) / 2)

    c.label(edge(X, Y, "accent", 2.2), r"e_1, \ \mathbb{Z}/2", pos="above left", gap=5)
    c.label(edge(Y, Z, "accent", 2.2), r"e_2, \ \mathbb{Z}/3", pos="above right", gap=5)
    c.label(edge(X, Z, "ink", 0.8), r"e_3, \ 1", pos="below", gap=4)
    r = 0.42
    ring = [(X[0] - r + r * math.cos(math.radians(t)), X[1] + r * math.sin(math.radians(t))) for t in range(0, 361, 6)]
    c.path(ring, color="ink", width=0.8)
    c.path(ring[: len(ring) // 2 + 2], color="ink", width=0.8, arrow="->")
    c.label((X[0] - 2 * r, 0), r"e_4, \ \mathbb{Z}/2", pos="left", gap=4)
    c.point(X, r"\mathbb{Z}/4", pos="below right", r=2.4, gap=4)
    c.point(Y, r"\mathbb{Z}/6", pos="above", r=2.4, gap=5)
    c.point(Z, r"\mathbb{Z}/3", pos="right", r=2.4, gap=5)

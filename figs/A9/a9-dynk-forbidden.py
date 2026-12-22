"""A9, Chapter 9, fig:dynk-forbidden. Four graphs that no admissible set has.

The program writes the matrix of inner products of each graph, with 1 on the diagonal and -sqrt(m)/2 for m edges, and
checks that it has an eigenvalue that is not positive. So the vectors cannot be independent unit vectors.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure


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


R = 0.95
RING = {f"c{k}": (R * math.cos(math.radians(90 + 72 * k)), R * math.sin(math.radians(90 + 72 * k))) for k in range(5)}
STAR = {"z": (0, 0)} | {f"s{k}": (0.95 * math.cos(math.radians(45 + 90 * k)), 0.95 * math.sin(math.radians(45 + 90 * k)))
                        for k in range(4)}
CHAIN = {"v1": (0, 0), "v2": (0.8, 0), "v3": (1.6, 0)}
TWO = CHAIN | {"a": (-0.6, 0.7), "b": (-0.6, -0.7), "c": (2.2, 0.7), "d": (2.2, -0.7)}
DOUBLE = {"a": (-0.85, 0)} | CHAIN | {"b": (2.45, 0)}
SHRUNK = [("v1", "v2", 1), ("v2", "v3", 1)]
GRAPHS = [
    (RING, [(f"c{k}", f"c{(k + 1) % 5}", 1) for k in range(5)], []),
    (STAR, [("z", f"s{k}", 1) for k in range(4)], []),
    (TWO, [("v1", "a", 1), ("v1", "b", 1), ("v3", "c", 1), ("v3", "d", 1)], SHRUNK),
    (DOUBLE, [("a", "v1", 2), ("v3", "b", 2)], SHRUNK),
]
for places, edges, inner in GRAPHS:
    names = list(places)
    g = np.eye(len(names))
    for p, q, m in edges + inner:
        i, j = names.index(p), names.index(q)
        g[i, j] = g[j, i] = -math.sqrt(m) / 2
    assert np.linalg.eigvalsh(g)[0] < 1e-9
for _, edges, inner in GRAPHS[2:]:                       # the shrunk chain gets four edges
    assert inner and sum(m for _, _, m in edges) == 4

ALT = ("Four graphs. (a) A cycle with five vertices. (b) A vertex in the middle that is joined to four others. (c) A "
       "chain of three vertices in color, with two more vertices joined to each end. (d) A chain of five vertices whose "
       "first and last edges are double. The three middle vertices and the two edges between them are in color.")


@figure("a9-dynk-forbidden", size=(FULL, 1.6), alt=ALT)
def forbidden(c):
    c.view(-1.15, 12.05, -1.75, 1.2)
    for (places, edges, inner), x0, mid, name in zip(GRAPHS, (0, 2.95, 5.35, 9.3), (0, 2.95, 6.15, 10.1), "abcd"):
        at = {k: (x0 + x, y) for k, (x, y) in places.items()}
        for p, q, m in edges:
            link(c, at[p], at[q], m, arrow=False, gap=0.15)
        for p, q, _ in inner:
            link(c, at[p], at[q], color="accent", width=1.4)
        for k, p in at.items():
            on = k.startswith("v")
            c.point(p, hollow=not on, r=2.4, color="accent" if on else "ink")
        c.text((mid, -1.5), f"({name})", size="footnotesize")

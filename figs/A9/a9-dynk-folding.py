"""A9, Chapter 9, fig:dynk-folding. E_6 folds to F_4, and D_4 folds to G_2.

The program takes the inner products of the simple roots from the diagrams E_6 and D_4, averages the roots of each orbit
of the symmetry, and checks that the averages have the Cartan matrices of F_4 and G_2.
"""

import math
from fractions import Fraction

from mhb.figlib import FULL, figure


def link(c, p, q, lines=1, color="ink", arrow=True, gap=0.13, head=0.13, width=0.8):
    """The edge from p to q. Two or three lines get an arrow head in the middle that points from p to q."""
    gap *= 0.6 if lines == 3 else 1
    d = math.dist(p, q)
    u = ((q[0] - p[0]) / d, (q[1] - p[1]) / d)
    for k in range(lines):
        t = (k - (lines - 1) / 2) * gap
        c.segment((p[0] - t * u[1], p[1] + t * u[0]), (q[0] - t * u[1], q[1] + t * u[0]), color=color, width=width)
    if lines > 1 and arrow:
        m = ((p[0] + q[0]) / 2, (p[1] + q[1]) / 2)
        for s in (1, -1):
            back = (m[0] - 0.7 * head * u[0] - s * 1.6 * head * u[1], m[1] - 0.7 * head * u[1] + s * 1.6 * head * u[0])
            c.segment((m[0] + 0.9 * head * u[0], m[1] + 0.9 * head * u[1]), back, color=color, width=width)


E6 = [(1, 3), (3, 4), (4, 5), (5, 6), (2, 4)]
D4 = [(1, 2), (2, 3), (2, 4)]
F4_ORBITS = [(2,), (4,), (3, 5), (1, 6)]                  # these become the vertices 1, 2, 3, 4 of F_4
G2_ORBITS = [(1, 3, 4), (2,)]                             # these become the vertices 1, 2 of G_2


def folded(edges, orbits):
    """The matrix with the entries 2 (b_i, b_j) / (b_j, b_j) for the averages b_i of the orbits."""
    def ip(i, j):
        return 2 if i == j else -1 if (i, j) in edges or (j, i) in edges else 0
    g = [[Fraction(sum(ip(i, j) for i in a for j in b), len(a) * len(b)) for b in orbits] for a in orbits]
    return [[2 * g[i][j] / g[j][j] for j in range(len(g))] for i in range(len(g))]


assert folded(E6, F4_ORBITS) == [[2, -1, 0, 0], [-1, 2, -2, 0], [0, -1, 2, -1], [0, 0, -1, 2]]
assert folded(D4, G2_ORBITS) == [[2, -1], [-3, 2]]

ALT = ("Left: the diagram E_6, with the vertices 2 and 4 on a line, and the pairs 3, 5 and 1, 6 above each other. A "
       "gray arrow leads down to F_4, the chain 1, 2, 3, 4 with a double line and an arrow from 2 to 3. Right: the diagram "
       "D_4, with the vertices 1, 3 and 4 above each other and the vertex 2 to the right. A gray arrow leads down to "
       "G_2, two vertices with a triple line and an arrow from 2 to 1. The vertices of an orbit and the vertex below them "
       "have the same color.")
COLORS = ["ink", "series1", "series2", "series3"]


def vertex(c, p, name, color, pos):
    c.point(p, r=2.8, color=color)
    c.label(p, str(name), pos=pos, size="footnotesize", gap=5)


@figure("a9-dynk-folding", size=(5.0, 2.7), alt=ALT)
def folding(c):
    c.view(-1.5, 8.6, -2.75, 2.7)
    e6 = {2: (0, 1.5), 4: (1.1, 1.5), 3: (2.2, 2.1), 5: (2.2, 0.9), 1: (3.3, 2.1), 6: (3.3, 0.9)}
    for i, j in E6:
        link(c, e6[i], e6[j])
    f4 = [(k * 1.1, -1.9) for k in range(4)]
    for p, q, m in ((0, 1, 1), (1, 2, 2), (2, 3, 1)):
        link(c, f4[p], f4[q], m)
    for k, orbit in enumerate(F4_ORBITS):
        for v in orbit:
            vertex(c, e6[v], v, COLORS[k], -90 if v in (5, 6) else 90)
        vertex(c, f4[k], k + 1, COLORS[k], -90)
        assert all(abs(e6[v][0] - f4[k][0]) < 1e-9 for v in orbit)
    d4 = {1: (6.6, 2.3), 3: (6.6, 1.5), 4: (6.6, 0.7), 2: (7.9, 1.5)}
    for i, j in D4:
        link(c, d4[i], d4[j])
    g2 = [(6.6, -1.9), (7.9, -1.9)]
    link(c, g2[1], g2[0], 3)
    for k, orbit in enumerate(G2_ORBITS):
        for v in orbit:
            vertex(c, d4[v], v, COLORS[1 - k], 180 if k == 0 else 0)
        vertex(c, g2[k], k + 1, COLORS[1 - k], -90)
    for x in (1.65, 7.25):
        c.arrow((x, 0.2), (x, -1.25), color="muted", width=0.9)
    for p, name in (((-0.9, 1.5), "E_6"), ((-0.9, -1.9), "F_4"), ((5.6, 1.5), "D_4"), ((5.6, -1.9), "G_2")):
        c.label(p, name, pos="center")

"""A9, Chapter 9, fig:dynk-opening. The connected Dynkin diagrams with the numbers of Bourbaki.

The program builds the Cartan matrix of each diagram and checks its determinant: n + 1 for A_n, 2 for B_n and C_n, 4 for
D_n, for every rank up to 9, and 3, 2, 1, 1, 1 for E_6, E_7, E_8, F_4 and G_2. It draws the lists of edges that it checked.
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


def cartan(n, edges):
    """The Cartan matrix of a diagram. An edge (i, j, m) has m lines, and for m > 1 its arrow goes from i to j."""
    c = [[2 if i == j else 0 for j in range(n)] for i in range(n)]
    for i, j, m in edges:
        c[i - 1][j - 1], c[j - 1][i - 1] = -m, -1
    return c


def det(m):
    m, d = [[Fraction(x) for x in r] for r in m], Fraction(1)
    for k in range(len(m)):
        assert m[k][k] != 0
        d *= m[k][k]
        for r in m[k + 1:]:
            t = r[k] / m[k][k]
            r[:] = [x - t * y for x, y in zip(r, m[k])]
    return d


def chain(*v):
    return [(i, j, 1) for i, j in zip(v, v[1:])]


SERIES = {
    "A": (1, lambda n: chain(*range(1, n + 1)), lambda n: n + 1),
    "B": (2, lambda n: chain(*range(1, n)) + [(n - 1, n, 2)], lambda n: 2),       # the arrow goes to n
    "C": (3, lambda n: chain(*range(1, n)) + [(n, n - 1, 2)], lambda n: 2),       # the arrow comes from n
    "D": (4, lambda n: chain(*range(1, n)) + [(n - 2, n, 1)], lambda n: 4),
}
for first, edges, value in SERIES.values():
    for rank in range(first, 10):
        assert det(cartan(rank, edges(rank))) == value(rank)


def e(n):
    """The places and the edges of E_n: the chain 1, 3, 4, ..., n with the vertex 2 under 4."""
    row = [1, 3] + list(range(4, n + 1))
    return {v: (k, 0) for k, v in enumerate(row)} | {2: (2, -1)}, chain(*row) + [(2, 4, 1)]


SINGLE = [("E_6", *e(6), 3), ("E_7", *e(7), 2), ("E_8", *e(8), 1),
          ("F_4", {i: (i - 1, 0) for i in (1, 2, 3, 4)}, [(1, 2, 1), (2, 3, 2), (3, 4, 1)], 1),
          ("G_2", {1: (0, 0), 2: (1, 0)}, [(2, 1, 3)], 1)]
for _, at, edges, value in SINGLE:
    assert det(cartan(len(at), edges)) == value

ALT = ("Nine rows of graphs in two columns. On the left are the series A_n for n at least 1, B_n for n at least 2, C_n "
       "for n at least 3 and D_n for n at least 4. Each is a chain with the vertices 1, 2, dots, n. In B_n a double line "
       "with an arrow goes from n - 1 to n, in C_n from n to n - 1. In D_n the vertex n - 2 is joined to n - 1 and to n. "
       "On the right E_6, E_7 and E_8 are the chains 1, 3, 4, and so on, with the vertex 2 below 4. F_4 is the chain "
       "1, 2, 3, 4 with a double line and an arrow from 2 to 3. G_2 has a triple line with an arrow from 2 to 1.")


def vertex(c, p, name, pos=90):
    c.point(p, hollow=True, r=2.4)
    c.label(p, name, pos=pos, size="scriptsize", gap=4)


def head(c, x, y, name, words=""):
    c.label((x, y + (0.22 if words else 0)), name, pos="center", color="accent")
    if words:
        c.label((x, y - 0.38), words, pos="center", size="scriptsize", color="muted")


@figure("a9-dynk-opening", size=(FULL, 3.35), alt=ALT)
def opening(c):
    c.view(-1.9, 14.35, -9.0, 0.95)
    for y, (name, (first, _, _)) in zip((0, -2.4, -4.8, -7.4), SERIES.items()):
        head(c, -1.2, y, f"{name}_n", rf"n \geq {first}")
        last = 4.2 if name != "D" else 3.2
        link(c, (0, y), (1, y))
        c.segment((1, y), (1.45, y), width=0.8)
        c.label(((1 + last - 1) / 2 if name != "D" else 2.1, y), r"\cdots", pos="center")
        vertex(c, (0, y), "1")
        vertex(c, (1, y), "2")
        if name == "D":
            c.segment((2.75, y), (last, y), width=0.8)
            for q, k in (((4.1, y + 0.65), "n-1"), ((4.1, y - 0.65), "n")):
                link(c, (last, y), q)
                vertex(c, q, k, pos=0)
            vertex(c, (last, y), "n-2", pos=100)
        else:
            c.segment((2.75, y), (last - 1, y), width=0.8)
            p, q = (last - 1, y), (last, y)
            if name == "C":
                link(c, q, p, 2)
            else:
                link(c, p, q, 2 if name == "B" else 1)
            vertex(c, p, "n-1")
            vertex(c, q, "n")
    for y, (name, at, edges, _) in zip((0, -2.1, -4.2, -6.4, -8.1), SINGLE):
        head(c, 6.7, y, name)
        put = {v: (7.8 + x, y + dy) for v, (x, dy) in at.items()}
        for i, j, m in edges:
            link(c, put[i], put[j], m)
        for v, p in put.items():
            vertex(c, p, str(v), pos=0 if at[v][1] < 0 else 90)

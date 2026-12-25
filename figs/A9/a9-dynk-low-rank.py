"""A9, Chapter 9, fig:dynk-low-rank. Equal diagrams in small rank: B_2 and C_2, D_2 and A_1 x A_1, D_3 and A_3.

The program computes the Cartan matrices from the bases in coordinates and checks that a permutation of the numbers
carries each matrix to its partner.
"""

import math
from fractions import Fraction

from mhb.figlib import figure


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


def matrix(base):
    def dot(u, v):
        return sum(x * y for x, y in zip(u, v))
    return [[Fraction(2 * dot(u, v), dot(v, v)) for v in base] for u in base]


def moved(m, order):
    return [[m[i][j] for j in order] for i in order]


B2, C2 = matrix([(1, -1), (0, 1)]), matrix([(1, -1), (0, 2)])
D2 = matrix([(1, -1), (1, 1)])
D3 = matrix([(1, -1, 0), (0, 1, -1), (0, 1, 1)])
A3 = matrix([(1, -1, 0, 0), (0, 1, -1, 0), (0, 0, 1, -1)])
assert B2 == [[2, -2], [-1, 2]] and moved(B2, (1, 0)) == C2
assert D2 == [[2, 0], [0, 2]]
assert moved(D3, (1, 0, 2)) == A3                          # the vertices 2, 1, 3 of D_3 are the chain 1, 2, 3 of A_3

ALT = ("Three pairs of diagrams, one above the other. Left: B_2 has a double line with an arrow from 1 to 2, and C_2 a "
       "double line with an arrow from 2 to 1. The vertices of C_2 are drawn in the order 2, 1, so the pictures agree. Middle: D_2 "
       "and A_1 x A_1 are two vertices without an edge. Right: D_3 is a chain with the numbers 2, 1, 3, and A_3 is a chain "
       "with the numbers 1, 2, 3.")


@figure("a9-dynk-low-rank", size=(5.0, 1.65), alt=ALT)
def low(c):
    c.view(-1.2, 10.9, -2.35, 0.85)
    rows = [(0, "B_2", "C_2", (1.1, 0), ("1", "2"), ("2", "1"), 2), (4.4, r"D_2", r"A_1 \times A_1", (1.1, 0), ("1", "2"), ("1", "1"), 0),
            (8.4, "D_3", "A_3", (1.0, 0), ("2", "1", "3"), ("1", "2", "3"), 1)]
    for x, top, bottom, step, up, down, lines in rows:
        for y, name, numbers in ((0, top, up), (-1.7, bottom, down)):
            pts = [(x + k * step[0], y) for k in range(len(numbers))]
            for p, q in zip(pts, pts[1:]):
                if lines:
                    link(c, p, q, lines)
            for p, k in zip(pts, numbers):
                c.point(p, hollow=True, r=2.6)
                c.label(p, k, pos=90, size="footnotesize", gap=5)
            c.label((x - 0.3, y), name, pos="left", color="accent")

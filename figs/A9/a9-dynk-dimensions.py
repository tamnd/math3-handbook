"""A9, Chapter 9, fig:dynk-dimensions. The dimensions of the simple Lie algebras of rank at most 8.

The program computes the positive roots of every Cartan matrix of rank at most 8 by root strings, as in
thm:dynk-cartan-determines. The dimension is the rank plus twice the number of positive roots. It checks the formulas of
the table in Section 9.1.
"""

import math

from mhb.figlib import figure


def cartan(n, edges):
    c = [[2 if i == j else 0 for j in range(n)] for i in range(n)]
    for i, j, m in edges:
        c[i - 1][j - 1], c[j - 1][i - 1] = -m, -1
    return c


def dim(c):
    n = len(c)
    level = [tuple(int(i == j) for j in range(n)) for i in range(n)]
    roots = set(level)
    while level:
        new = set()
        for b in level:
            for i in range(n):
                r, low = 0, list(b)
                while True:
                    low[i] -= 1
                    if tuple(low) not in roots:
                        break
                    r += 1
                if sum(b) > 1 or b[i] == 0:
                    if r - sum(b[j] * c[j][i] for j in range(n)) >= 1:
                        new.add(tuple(x + (k == i) for k, x in enumerate(b)))
        roots |= new
        level = sorted(new)
    return n + 2 * len(roots)


def chain(*v):
    return [(i, j, 1) for i, j in zip(v, v[1:])]


A = {n: dim(cartan(n, chain(*range(1, n + 1)))) for n in range(1, 9)}
BB = {n: dim(cartan(n, chain(*range(1, n)) + [(n - 1, n, 2)])) for n in range(2, 9)}
CC = {n: dim(cartan(n, chain(*range(1, n)) + [(n, n - 1, 2)])) for n in range(2, 9)}
DD = {n: dim(cartan(n, chain(*range(1, n)) + [(n - 2, n, 1)])) for n in range(4, 9)}
E = {n: dim(cartan(n, chain(1, *range(3, n + 1)) + [(2, 4, 1)])) for n in (6, 7, 8)}
X = [("G_2", 2, dim(cartan(2, [(2, 1, 3)]))), ("F_4", 4, dim(cartan(4, [(1, 2, 1), (2, 3, 2), (3, 4, 1)])))]
X += [(f"E_{n}", n, d) for n, d in E.items()]
assert all(d == n * (n + 2) for n, d in A.items()) and BB == CC
assert all(d == n * (2 * n + 1) for n, d in BB.items()) and all(d == n * (2 * n - 1) for n, d in DD.items())
assert [d for _, _, d in X] == [14, 52, 78, 133, 248]

ALT = ("Dimension against rank from 1 to 8. The points of A_n rise from 3 to 80, those of B_n and C_n from 10 at rank 2 to "
       "136, and those of D_n from 28 at rank 4 to 120. Each series is joined by a thin line. Five squares in color are "
       "G_2 with 14, F_4 with 52, E_6 with 78, E_7 with 133 and E_8 with 248. E_6 lies on the curve of B_n and C_n, and "
       "E_8 is far above all others.")
SX, SY = 1.0, 0.0165


@figure("a9-dynk-dimensions", size=(5.0, 3.2), alt=ALT)
def dimensions(c):
    c.view(-0.25, 9.6, -0.75, 4.75)
    for d in (50, 100, 150, 200, 250):
        c.segment((0.3, d * SY), (8.4, d * SY), color="light", width=0.4)
    c.arrow((0.3, 0), (8.75, 0), width=0.5)
    c.arrow((0.3, 0), (0.3, 4.5), width=0.5)
    c.text((8.8, -0.02), "rank", pos="right", size="footnotesize")
    c.text((0.3, 4.5), "dimension", pos="right", size="footnotesize")
    for n in range(1, 9):
        c.tick((n * SX, 0), (0, 1))
        c.label((n * SX, 0), str(n), pos="below", size="footnotesize")
    for d in (0, 50, 100, 150, 200, 250):
        c.label((0.3, d * SY), str(d), pos="left", size="footnotesize")
    for data, name, dash, hollow in ((A, "A_n", "solid", False), (BB, "B_n, C_n", "solid", True),
                                     (DD, "D_n", "dashed", False)):
        pts = [(n * SX, d * SY) for n, d in data.items()]
        c.polyline(pts, color="muted", width=0.7, dash=dash)
        for p in pts:
            c.point(p, r=1.9, hollow=hollow)
        c.label(pts[-1], name, pos="right", size="footnotesize", gap=5)
    s = 0.09
    for name, n, d in X:
        x, y = n * SX, d * SY
        c.polygon([(x - s, y - s), (x + s, y - s), (x + s, y + s), (x - s, y + s)], fill="accent", color="accent", width=0.5)
        c.label((x, y), rf"{name}\colon {d}", pos="above left", color="accent", size="footnotesize", gap=4)

"""A10, Chapter 7, fig:lieh-table. Multiplication tables of three algebras with the basis 1, x.

The program multiplies pairs (a, b) for a + b x with x^2 = r, checks the associative law, and compares r = 1 with the
product of k x k in the basis 1 = (1, 1), x = (1, -1).
"""

from itertools import product

from mhb.figlib import FULL, figure

R = range(-2, 3)


def mul(p, q, r):
    return p[0] * q[0] + r * p[1] * q[1], p[0] * q[1] + p[1] * q[0]


def pair(p):
    return p[0] + p[1], p[0] - p[1]


for r in (0, 1, 3):
    for p, q, s in product([(1, 0), (0, 1), (2, -1)], repeat=3):
        assert mul(mul(p, q, r), s, r) == mul(p, mul(q, s, r), r)
for p, q in product(product(R, R), repeat=2):
    a, b = pair(p), pair(q)
    assert pair(mul(p, q, 1)) == (a[0] * b[0], a[1] * b[1])

TABLES = ((r"k[x]/(x^2)", "0"), (r"k[x]/(x^2 - t)", "t"), (r"k \times k", "1"))
ALT = ("Three multiplication tables with the rows and columns 1 and x. In all of them 1 times 1 is 1 and 1 times x is "
       "x. The colored cell for x times x contains 0 in the first table, t in the second and 1 in the third. The "
       "algebras are k[x]/(x squared), k[x]/(x squared minus t) and k times k.")
GAP, S = 4.0, 0.8


@figure("a10-lieh-table", size=(FULL, 1.9), alt=ALT)
def table(c):
    for i, (name, square) in enumerate(TABLES):
        X = i * GAP
        c.region([(X + S, -S), (X + 2 * S, -S), (X + 2 * S, -2 * S), (X + S, -2 * S)], color="accent", k=0.75)
        for k in range(3):
            c.segment((X, -k * S), (X + 2 * S, -k * S), color="muted", width=0.5)
            c.segment((X + k * S, 0), (X + k * S, -2 * S), color="muted", width=0.5)
        for k, t in enumerate(("1", "x")):
            c.label((X + (k + 0.5) * S, 0.38), t, pos="center", color="muted")
            c.label((X - 0.38, -(k + 0.5) * S), t, pos="center", color="muted")
        cells = (("1", "x"), ("x", square))
        for a in range(2):
            for b in range(2):
                c.label((X + (b + 0.5) * S, -(a + 0.5) * S), cells[a][b], pos="center")
        c.label((X + S, -2 * S - 0.55), name, pos="center")

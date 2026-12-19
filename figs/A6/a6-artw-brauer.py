"""A6, Chapter 11, fig:artw-brauer. Brauer's lemma in M_2(Q): the left ideal L of first-column matrices is Re.

A matrix of L is drawn as the point (u, v) of its first column. For a = (2, 1), right multiplication by a sends x to
2x, so La = L, and the element e of L with ea = a is e = (1, 1/2). The program checks xa = 2x on L, ea = a,
e^2 = e, that the matrices x of L with xa = 0 are only 0, and that Re = L.
"""

from fractions import Fraction as Q
from itertools import product

from mhb.figlib import FULL, figure


def mul(x, y):
    return [[sum(x[i][k] * y[k][j] for k in range(2)) for j in range(2)] for i in range(2)]


def col(u, v):
    return [[Q(u), Q(0)], [Q(v), Q(0)]]


VALS = [Q(n, 2) for n in range(-4, 5)]
a = col(2, 1)
e = col(1, Q(1, 2))
for u, v in product(VALS, repeat=2):
    x = col(u, v)
    assert mul(x, a) == col(2 * u, 2 * v)
    assert (mul(x, a) == col(0, 0)) == (u == v == 0)
    assert mul(x, e) == x
    r = [[u, v], [v - u, 2 * u]]
    assert mul(r, e) == col(u + v / 2, v - u + u)
assert mul(e, a) == a and mul(e, e) == e
X = col(Q(3, 2), Q(-1))
assert mul(X, a) == col(3, -2)

ALT = ("Axes u and v for the first column of a matrix in L. Points e at 1 comma one half, a at 2 comma 1, and x at "
       "3 halves comma minus 1 with x a at 3 comma minus 2. Dashed arrows from e to a and from x to x a are labelled "
       "times a. Right multiplication by a doubles every point of L.")


@figure("a6-artw-brauer", size=(FULL, 2.2), alt=ALT)
def brauer(c):
    c.axes(-0.4, 3.6, -2.4, 1.6, xlabel="u", ylabel="v", xticks=(), yticks=())
    pts = [((1, 0.5), "e", (2, 1), "a = ea"), ((1.5, -1), "x", (3, -2), "xa = 2x")]
    for p, lp, q, lq in pts:
        c.arrow(p, q, color="muted", dash="dashed", label=r"\cdot a", pos="above" if p[1] > 0 else "below", at=0.5)
        c.point(p, lp, pos="above left" if p[1] > 0 else "left", color="accent")
        c.point(q, lq, pos="right", color="accent")

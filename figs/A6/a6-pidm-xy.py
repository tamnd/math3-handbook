"""A6, Chapter 4, fig:pidm-xy. The monomials of k[x, y] in the ideal (x, y).

The program lists the monomials x^i y^j with i, j <= 4, checks that the ideal (x, y) holds all of them except 1
(a monomial is in it when it is divisible by x or by y), that the multiples of x are the ones with i >= 1, the
multiples of y the ones with j >= 1, and that the two sets meet in the multiples of xy, the ones with i, j >= 1.
It also checks that y * x - x * y = 0 as a relation between the generators: the vector (y, -x) is not 0 but sends
the generators x, y to y x - x y = 0.
"""

from mhb.figlib import FULL, figure

M = [(i, j) for i in range(5) for j in range(5)]
IDEAL = [m for m in M if m[0] >= 1 or m[1] >= 1]
MX = {m for m in M if m[0] >= 1}
MY = {m for m in M if m[1] >= 1}
assert set(M) - set(IDEAL) == {(0, 0)} and len(IDEAL) == 24
assert MX & MY == {m for m in M if m[0] >= 1 and m[1] >= 1} and len(MX & MY) == 16
assert MX | MY == set(IDEAL)


def times(p, q):
    """Product of polynomials stored as {(i, j): coefficient}."""
    r = {}
    for (a, b), s in p.items():
        for (c, d), t in q.items():
            r[(a + c, b + d)] = r.get((a + c, b + d), 0) + s * t
    return {m: v for m, v in r.items() if v}


X, Y = {(1, 0): 1}, {(0, 1): 1}
rel = times(Y, X)
for m, v in times({(1, 0): -1}, Y).items():
    rel[m] = rel.get(m, 0) + v
assert {m: v for m, v in rel.items() if v} == {}

ALT = ("A 5 by 5 grid of dots, the monomials x^i y^j with i across and j up, both from 0 to 4. The dot at the origin, "
       "the monomial 1, is hollow. The columns with i at least 1 are tinted in one colour (the multiples of x), the "
       "rows with j at least 1 in another (the multiples of y), and the square where they overlap, the multiples of "
       "xy, in a third. The dots for x, y and xy are labelled.")


@figure("a6-pidm-xy", size=(FULL * 0.55, 2.4), alt=ALT)
def xy(c):
    h = 0.4
    c.region([(1 - h, -h), (4 + h, -h), (4 + h, 1 - h), (1 - h, 1 - h)], color="series1")
    c.region([(-h, 1 - h), (1 - h, 1 - h), (1 - h, 4 + h), (-h, 4 + h)], color="series2")
    c.region([(1 - h, 1 - h), (4 + h, 1 - h), (4 + h, 4 + h), (1 - h, 4 + h)], color="series3")
    for i, j in M:
        c.point((i, j), hollow=(i, j) == (0, 0), r=1.8)
    c.label((0, 0), "1", pos="below left", size="scriptsize")
    c.label((1, 0), "x", pos="below", size="scriptsize", color="series1")
    c.label((0, 1), "y", pos="left", size="scriptsize", color="series2")
    c.label((1, 1), "xy", pos="above right", size="scriptsize", color="series3")
    c.label((2.5, -0.9), "i", pos="center", size="scriptsize", gap=0)
    c.label((-0.9, 2.5), "j", pos="center", size="scriptsize", gap=0)

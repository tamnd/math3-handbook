"""A7, Chapter 10, fig:dede-lex. The group Z^2 with the lexicographic order, the value group of the valuation of ex:dede-lex.

The value of a polynomial in x, y is its smallest exponent pair (i, j), first by i and then by j. The program checks on
sample polynomials that the value is additive, that the region i > 0 or i = 0, j >= 0 is closed under addition and
contains one of each pair of opposite values, and that x lies above every power of y.
"""

from itertools import product

from mhb.figlib import WIDE, figure, tint


def value(f):
    return min(e for e, c in f.items() if c)


def mul(f, g):
    out = {}
    for (a, c), (b, d) in product(f.items(), g.items()):
        e = (a[0] + b[0], a[1] + b[1])
        out[e] = out.get(e, 0) + c * d
    return out


SAMPLES = [{(1, 0): 1}, {(0, 1): 1}, {(1, 0): 1, (0, 1): 1}, {(0, 2): 3, (2, 0): -1}, {(1, 1): 2, (1, 0): 5, (0, 3): 1}]
assert all(value(mul(f, g)) == tuple(a + b for a, b in zip(value(f), value(g))) for f in SAMPLES for g in SAMPLES)
GRID = list(product(range(-2, 3), repeat=2))
UP = {e for e in GRID if e >= (0, 0)}   # Python compares pairs lexicographically
assert UP == {(i, j) for i, j in GRID if i > 0 or (i == 0 and j >= 0)}
assert all((e in UP) or (-e[0], -e[1]) in UP for e in GRID)
assert all((1, 0) > (0, n) for n in range(1000))

ALT = ("A grid of integer points from -2 to 2 in both directions. The region of the values at least 0 is shaded: the "
       "origin, the points above it, and everything to its right. Its points are filled, the other points are "
       "hollow. The origin is labeled 0, the point to its right v(x), and the points above it v(y) and v(y^2).")

COL = "accent"


@figure("a7-dede-lex", size=(WIDE * 0.72, 2.5), alt=ALT)
def lex(c):
    c.region([(-0.3, -0.25), (0.5, -0.25), (0.5, -2.4), (2.5, -2.4), (2.5, 2.4), (-0.3, 2.4)], color=COL, k=0.85)
    c.segment((-2.4, 0), (2.5, 0), color="muted", width=0.4)
    c.segment((0, -2.4), (0, 2.4), color="muted", width=0.4)
    for e in GRID:
        c.point(e, color=COL, hollow=e not in UP, r=2.2)
    c.label((0, 0), "0", pos="below left", size="footnotesize")
    c.label((1, 0), "v(x)", pos="above right", size="footnotesize", halo=False)
    c.label((0, 1), "v(y)", pos="above right", size="footnotesize")
    c.label((0, 2), "v(y^2)", pos="below right", size="footnotesize")
    c.label((2.55, 0), "i", pos="right", size="footnotesize", color="muted")
    c.label((0, 2.45), "j", pos="above", size="footnotesize", color="muted")

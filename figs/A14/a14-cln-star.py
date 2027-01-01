"""A14, Chapter 10, fig:cln-star. The star composition f * g of a binary f and a ternary g: six arguments in two
blocks of three, with one copy of g on each block. Checked on {0, 1, 2}: with the place (i - 1) m + l of the pair
(i, l), f * g equals f(g^pi_1, g^pi_2) at all 729 inputs, for pi_i(l) = (i - 1) m + l; and the star composition
is associative at 500 random inputs for each of 20 random triples of operations of arities 2, 3, 2
(seeded)."""

import random
from itertools import product

from mhb.figlib import figure


def star(f, n, g, m):
    return lambda a: f(tuple(g(tuple(a[i * m + l] for l in range(m))) for i in range(n)))


def table(n, rnd):
    t = {a: rnd.randrange(3) for a in product(range(3), repeat=n)}
    return lambda a: t[tuple(a)]


rnd = random.Random(2027)
f, g = table(2, rnd), table(3, rnd)
fg = star(f, 2, g, 3)
for a in product(range(3), repeat=6):
    minors = [g(tuple(a[(i - 1) * 3 + l - 1] for l in (1, 2, 3))) for i in (1, 2)]
    assert fg(a) == f(tuple(minors))
for _ in range(20):
    p, q, h = table(2, rnd), table(3, rnd), table(2, rnd)
    left = star(star(p, 2, q, 3), 6, h, 2)
    right = star(p, 2, star(q, 3, h, 2), 6)
    for _ in range(500):
        a = tuple(rnd.randrange(3) for _ in range(12))
        assert left(a) == right(a)

ALT = ("A tree. A box f at the top, with an arrow out of it labelled f star g of a, has two arrows coming in from two boxes g. The left box g reads the three "
       "inputs a11, a12, a13, and the right box g reads the three inputs a21, a22, a23.")


@figure("a14-cln-star", size=(4.2, 2.3), alt=ALT)
def star_fig(c):
    c.rounded_rect(2.2, 2.0, 2.8, 2.45, 0.06, color="series2")
    c.label((2.5, 2.225), "f", pos="center", size="scriptsize")
    c.arrow((2.5, 2.45), (2.5, 2.9), width=0.6)
    c.label((2.5, 2.9), r"(f \star g)(a)", pos="right", size="scriptsize")
    for i, gx in ((1, 1.0), (2, 4.0)):
        c.rounded_rect(gx - 0.3, 0.95, gx + 0.3, 1.4, 0.06, color="series1")
        c.label((gx, 1.175), "g", pos="center", size="scriptsize")
        c.arrow((gx, 1.4), (2.5 + (gx - 2.5) * 0.12, 2.0), width=0.6)
        for l in (1, 2, 3):
            x = gx + (l - 2) * 0.8
            c.point((x, 0.2), r=1.2)
            c.label((x, 0.2), f"a_{{{i},{l}}}", pos="below", size="scriptsize")
            c.segment((x, 0.24), (gx + (l - 2) * 0.2, 0.95), color="muted", width=0.5)

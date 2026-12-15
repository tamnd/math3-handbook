"""T1, Chapter 1, fig:zn-wilson-pairs. The units modulo 13 paired with their inverses.

The twelve units 1, ..., 12 sit on a circle. A chord joins each unit to its inverse: 2 and 7, 3 and 9, 4 and 10,
5 and 8, 6 and 11. Each pair has the product 1. Only 1 and 12 are their own inverses, the roots of x^2 = 1, and they
carry a ring. So the product of all twelve units is 1 * 12 = -1 (mod 13), which is Wilson's theorem for p = 13. The
program finds the inverses and checks the pairs and the product.
"""

import math

from mhb.figlib import figure

P = 13
INV = {a: next(x for x in range(1, P) if a * x % P == 1) for a in range(1, P)}
SELF = [a for a in INV if INV[a] == a]
PAIRS = sorted({tuple(sorted((a, INV[a]))) for a in INV if INV[a] != a})
assert SELF == [1, 12] and PAIRS == [(2, 7), (3, 9), (4, 10), (5, 8), (6, 11)]
assert math.factorial(P - 1) % P == P - 1


def at(k, r=1.0):
    t = math.radians(90 - 360 * (k - 1) / (P - 1))
    return (r * math.cos(t), r * math.sin(t))


ALT = ("A circle with twelve dots labelled 1 to 12 clockwise, 1 at the top. Chords join 2 to 7, 3 to 9, 4 to 10, "
       "5 to 8 and 6 to 11. The dots 1 and 12 carry orange rings.")


@figure("t1-zn-wilson-pairs", size=(2.4, 2.4), alt=ALT)
def pairs(c):
    c.circle((0, 0), 1.0, color="light", width=0.5)
    for a, b in PAIRS:
        c.segment(at(a), at(b), color="series1", width=0.9)
    for k in range(1, P):
        own = k in SELF
        c.point(at(k), color="series2" if own else "series1", r=2.0)
        c.label(at(k, 1.2), str(k), pos="center", size="footnotesize", color="series2" if own else "ink")
        if own:
            c.circle(at(k), 0.09, color="series2", width=0.7)

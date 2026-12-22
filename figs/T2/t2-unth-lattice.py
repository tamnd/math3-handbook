"""T2, Chapter 7, fig:unth-lattice. The unit lattice of the cubic field of discriminant 49, with its threefold symmetry.

The plane H is drawn with an orthonormal basis. The program checks that the rotation by 120 degrees maps the vector of a
to minus the vector of 1 + a, that the six shortest vectors have one length, and that the cell has the area sqrt(3) R_K
with R_K = 0.525...
"""

import math

from mhb.figlib import WIDE, figure

A = [2 * math.cos(2 * math.pi * k / 7) for k in (1, 2, 3)]
X = [math.log(abs(a)) for a in A]
Y = [math.log(abs(1 + a)) for a in A]
E1 = (1 / math.sqrt(2), -1 / math.sqrt(2), 0)
E2 = (1 / math.sqrt(6), 1 / math.sqrt(6), -2 / math.sqrt(6))


def flat(v):
    assert abs(sum(v)) < 1e-12
    return tuple(sum(p * q for p, q in zip(v, e)) for e in (E1, E2))


v, w = flat(X), flat(Y)
REG = abs(X[0] * Y[1] - X[1] * Y[0])
CELL = abs(v[0] * w[1] - v[1] * w[0])
assert int(1000 * REG) == 525 and math.isclose(CELL, math.sqrt(3) * REG)
SIX = {(1, 0): "a", (0, 1): "1 + a", (1, -1): "a(1 + a)^{-1}", (-1, 0): "a^{-1}", (0, -1): "(1 + a)^{-1}",
       (-1, 1): "(1 + a)a^{-1}"}


def pt(k, n):
    return (k * v[0] + n * w[0], k * v[1] + n * w[1])


LEN = math.hypot(*v)
ALL = {(k, n): pt(k, n) for k in range(-6, 7) for n in range(-6, 7)}
assert all(math.isclose(math.hypot(*ALL[s]), LEN) for s in SIX)
assert all(math.hypot(*p) > 1.5 * LEN for s, p in ALL.items() if s not in SIX and s != (0, 0))
co, si = -0.5, math.sqrt(3) / 2
ROT = [(co * v[0] - s * si * v[1], s * si * v[0] + co * v[1]) for s in (1, -1)]
assert any(math.dist(r, (-w[0], -w[1])) < 1e-9 for r in ROT)
RAD = 2.45
ALT = ("A hexagonal lattice of dots. Six arrows of the same length go from the center to the nearest dots, which are labelled "
       "with the units a, 1 + a, their quotient and the inverses. One rhombus with a corner at the center is shaded.")


@figure("t2-unth-lattice", size=(WIDE * 0.9, 3.3), alt=ALT)
def plot(c):
    c.region([(0, 0), pt(1, 0), pt(1, 1), pt(0, 1)], color="accent")
    for p in ALL.values():
        if abs(p[0]) <= RAD and abs(p[1]) <= 0.8 * RAD:
            c.point(p, color="ink", r=1.8)
    c.path([pt(*s) for s in sorted(SIX, key=lambda s: math.atan2(pt(*s)[1], pt(*s)[0]))], closed=True, color="muted",
           width=0.6, dash="dashed")
    for s, name in SIX.items():
        p = pt(*s)
        c.arrow((0, 0), p, color="accent" if s in ((1, 0), (0, 1)) else "ink")
        c.label(p, name, pos="right" if p[0] > 0 else "left", size="footnotesize", gap=6)

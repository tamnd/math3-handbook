"""A7, Chapter 1, fig:prsp-opening. Mumford's picture of Spec Z[x], with the curve V(x^2 + 1).

The bottom line is Spec Z, with the closed points 2, 3, 5 and 7. Over each prime p stands the fibre V(p), a copy of
Spec F_p[x], drawn as a vertical line, and over (0) the generic fibre, dashed. The curve V(x^2 + 1) is drawn as two
branches y = c + h(x) and y = c - h(x). They meet where x^2 + 1 has one point in the fibre and separate where it has
two.

The program factors x^2 + 1 modulo each prime and checks the picture against it: over 2 there is one double root, so
the branches meet with a vertical tangent (h behaves like a square root there); over 3 and 7 there is no root, so the
fibre has one point of degree 2 and the branches cross; over 5 there are two roots, 2 and 3, so the branches are
apart.
"""

import math

from mhb.figlib import FULL, figure, tint


def roots(p):
    """The roots of x^2 + 1 modulo p, each with its multiplicity."""
    rs = [r for r in range(p) if (r * r + 1) % p == 0]
    return [(r, 2 if (2 * r) % p == 0 else 1) for r in rs]


PRIMES = [2, 3, 5, 7]
ROOTS = {p: roots(p) for p in PRIMES}
assert ROOTS == {2: [(1, 2)], 3: [], 5: [(2, 1), (3, 1)], 7: []}
NPTS = {p: max(1, len(ROOTS[p])) for p in PRIMES}   # no root: one point (p, x^2 + 1) of degree 2
assert NPTS == {2: 1, 3: 1, 5: 2, 7: 1}

X = {2: 1.5, 3: 2.6, 5: 3.7, 7: 4.8}
X0, Y0, Y1, C, K = 0.5, 0.9, 3.5, 2.2, 0.39


def h(x):
    return K * math.sqrt(x - X[2]) * abs((x - X[3]) * (x - X[7]))


# The branches meet exactly over the primes with one point, and the meeting over 2 has a vertical tangent.
for p in PRIMES:
    assert (h(X[p]) < 1e-12) == (NPTS[p] == 1)
assert (h(X[2] + 1e-6) - h(X[2])) / 1e-6 > 100
assert all(Y0 < C - h(x) and C + h(x) < Y1 for x in [X[2] + k * 0.05 for k in range(75)])

ALT = ("Spec Z[x] in Mumford's style. A horizontal line at the bottom carries dots for the primes 2, 3, 5 and 7. Above "
       "each dot stands a vertical line, the fibre over that prime, and a dashed vertical line at the left stands over "
       "(0). A curve made of two branches, V(x^2 + 1), starts at the fibre over 2, where it touches the fibre at one "
       "point (2, x + 1). The branches cross at the fibre over 3 in the point (3, x^2 + 1), separate to meet the fibre "
       "over 5 in two points (5, x - 2) and (5, x - 3), and cross again at the fibre over 7 in (7, x^2 + 1).")

COL = "accent"


@figure("a7-prsp-opening", size=(FULL, 2.9), alt=ALT)
def opening(c):
    c.segment((0.1, 0.2), (5.5, 0.2), color=tint(COL, 0.45), width=2.4)
    c.label((5.5, 0.2), r"\operatorname{Spec}\mathbb{Z}", pos="right", size="footnotesize")
    c.segment((X0, Y0), (X0, Y1), color=tint(COL, 0.45), width=1.2, dash="dashed")
    c.label((X0, 0.2), "(0)", pos="below", size="footnotesize")
    for p, x in X.items():
        c.segment((x, Y0), (x, Y1), color=tint(COL, 0.45), width=1.2)
        c.point((x, 0.2), color=COL)
        c.label((x, 0.2), str(p), pos="below", size="footnotesize")
    c.label((X[5], Y1), "V(5)", pos="above", size="footnotesize")
    xs = [X[2] + (5.25 - X[2]) * (k / 200) ** 2 for k in range(201)]
    c.curve([(x, C + h(x)) for x in xs], color=COL)
    c.curve([(x, C - h(x)) for x in xs], color=COL)
    c.label((5.25, C + h(5.25)), "V(x^2 + 1)", pos="right", size="footnotesize", halo=True)
    c.point((X[2], C), color=COL)
    c.label((X[2], C), "(2, x + 1)", pos="left", size="footnotesize", halo=True)
    for p in (3, 7):
        c.point((X[p], C), color=COL)
    c.label((X[3], C - 0.5), "(3, x^2 + 1)", pos="below", size="footnotesize", halo=True)
    c.label((X[7] - 0.12, C), "(7, x^2 + 1)", pos="left", size="footnotesize")
    for y, pos, name in ((C + h(X[5]), "above", "(5, x - 2)"), (C - h(X[5]), "below", "(5, x - 3)")):
        c.point((X[5], y), color=COL)
        c.label((X[5], y), name, pos=pos, size="footnotesize", halo=True)

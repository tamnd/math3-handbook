"""A3, Chapter 10, fig:solv-central-q8. The central series of the quaternion group Q_8.

The program multiplies unit quaternions given as (sign, unit) pairs with units 1, i, j, k. It checks that the
center is {1, -1}, that every commutator lies in {1, -1} and that -1 is a commutator, so Q_8' = Z(Q_8) = {1, -1}.
Then Q_8 / Z is abelian of order 4 and [Q_8, Z] = {1}, so Q_8 > {1, -1} > {1} is a central series and Q_8 has
class 2.
"""

import math

from mhb.figlib import FULL, figure

TAB = {("1", u): (1, u) for u in "1ijk"}
TAB.update({(u, "1"): (1, u) for u in "1ijk"})
TAB.update({("i", "i"): (-1, "1"), ("j", "j"): (-1, "1"), ("k", "k"): (-1, "1"),
            ("i", "j"): (1, "k"), ("j", "k"): (1, "i"), ("k", "i"): (1, "j"),
            ("j", "i"): (-1, "k"), ("k", "j"): (-1, "i"), ("i", "k"): (-1, "j")})


def mul(a, b):
    s, u = TAB[(a[1], b[1])]
    return (a[0] * b[0] * s, u)


Q8 = [(s, u) for s in (1, -1) for u in "1ijk"]
ONE = (1, "1")


def inv(a):
    return next(b for b in Q8 if mul(a, b) == ONE)


CENTER = {a for a in Q8 if all(mul(a, b) == mul(b, a) for b in Q8)}
COMMS = {mul(mul(a, b), mul(inv(a), inv(b))) for a in Q8 for b in Q8}
assert CENTER == {(1, "1"), (-1, "1")}
assert COMMS == CENTER
assert all(mul(mul(a, z), mul(inv(a), inv(z))) == ONE for a in Q8 for z in CENTER)

ALT = ("Three nested discs. The centre holds 1. The middle disc adds -1 and is the center {1, -1}, which is also "
       "the derived subgroup. The outer disc adds i, -i, j, -j, k and -k and is Q_8. The quotients are the "
       "Klein group of order 4 and Z/2, and both layers are central.")


def disc(r, n=96):
    return [(r * math.cos(2 * math.pi * t / n), r * math.sin(2 * math.pi * t / n)) for t in range(n)]


OUTER = ["i", "j", "k", "-i", "-j", "-k"]


@figure("a3-solv-central-q8", size=(FULL, 3.2), alt=ALT)
def q8(c):
    c.region(disc(1.5), color="series1", k=0.6, edge="ink", width=0.5)
    c.region(disc(0.75), color="series2", k=0.6, edge="ink", width=0.5)
    c.label((0, 0.18), "1", pos="above", size="footnotesize")
    c.point((0, 0.18), color="ink", r=1.4)
    c.point((0, -0.32), color="ink", r=1.4)
    c.label((0, -0.32), "-1", pos="below", size="footnotesize")
    for t, name in enumerate(OUTER):
        a = math.pi / 2 + 2 * math.pi * t / 6
        p = (1.13 * math.cos(a), 1.13 * math.sin(a))
        c.point(p, color="ink", r=1.4)
        c.label(p, name, pos="right", size="footnotesize")
    c.label((-1.25, 1.15), r"Q_8", pos="above left", size="footnotesize")
    c.label((0, -0.52), r"Z = Q_8'", pos="below", size="scriptsize")
    c.label((2.0, 0.9), r"Q_8 / Z \cong \mathbb{Z}/2 \times \mathbb{Z}/2", pos="right", size="footnotesize",
            color="series1")
    c.label((2.0, 0.0), r"Z \cong \mathbb{Z}/2", pos="right", size="footnotesize", color="series2")
    c.label((2.0, -0.9), r"[Q_8, Q_8] \subseteq Z, \quad [Q_8, Z] = 1", pos="right", size="footnotesize")

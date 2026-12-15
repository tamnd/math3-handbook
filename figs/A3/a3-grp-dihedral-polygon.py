"""A3, Chapter 1, fig:grp-dihedral-polygon. On a regular pentagon, the product srs is the rotation r^(-1).

The places 1 to 5 of the pentagon are fixed in the plane, counterclockwise from the top. The rotation r turns by 72
degrees counterclockwise, and the reflection s is in the vertical axis through the place 1. The figure does s, then r,
then s, and the last pentagon shows the corners turned one step clockwise from the start: srs = r^(-1). The program
composes the permutations of the places and checks the result.
"""

import math

from mhb.figlib import FULL, figure, tint

N = 5
R = [(i + 1) % N for i in range(N)]
S = [(-i) % N for i in range(N)]
E = list(range(N))


def mul(p, q):
    return [p[q[i]] for i in range(N)]   # first q, then p


def inverse(p):
    q = [0] * N
    for i, x in enumerate(p):
        q[x] = i
    return q


STEPS = [E, S, mul(R, S), mul(S, mul(R, S))]
assert STEPS[3] == inverse(R)

RAD = 0.6
ANG = [90 + 360 * i / N for i in range(N)]


def at(x0, i, k=1.0):
    a = math.radians(ANG[i])
    return (x0 + k * RAD * math.cos(a), k * RAD * math.sin(a))


def pent(c, x0, p):
    c.polygon([at(x0, i) for i in range(N)], fill=tint("series1", 0.9), color="ink", width=0.8)
    inv = inverse(p)
    for j in range(N):
        c.label(at(x0, j, 1.35), str(inv[j] + 1), pos="center", size="footnotesize",
                color="series1" if inv[j] == 0 else "ink")


ALT = ("Four regular pentagons in a row with numbered corners, joined by arrows marked s, r and s. The first and "
       "third pentagons show the dashed vertical axis of s, the second a curved arrow for the turn r. The last "
       "pentagon shows the corners of the first one turned one step clockwise.")


@figure("a3-grp-dihedral-polygon", size=(FULL, 1.45), alt=ALT)
def dihedral(c):
    xs = [0.0, 2.3, 4.6, 6.9]
    for x, p in zip(xs, STEPS):
        pent(c, x, p)
    for x in (xs[0], xs[2]):
        c.segment((x, -0.75), (x, 0.75), color="series2", width=0.8, dash="dashed")
    c.arc((xs[1], 0), 0.2, 90, 160, color="series2", width=0.7, arrow="->")
    for x, name in zip(xs, ["s", "r", "s"]):
        c.arrow((x + 0.82, 0), (x + 2.3 - 0.82, 0), label=name, pos="above", at=0.5)
    c.label((xs[3], -1.05), "= r^{-1}", pos="center")

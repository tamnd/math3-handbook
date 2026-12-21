"""T4, Chapter 11, fig:cnum-curve.

The real points of y^2 = x^3 - 36x for -6 <= x <= 19, with the eight points that come from the eight triples of
the triangle 3, 4, 5: (-3, +-9), (-2, +-8), (12, +-36) and (18, +-72). These are +-P and +-(P + T_i) for
P = (-3, 9). The points 2P = (25/4, -35/8) and 3P = (-1.16..., -6.34...) are new, and the three points of order 2
are marked by crosses.

The method: the program adds points with exact fractions by the chord and tangent formulas, checks the eight
points and 2P against the text, and checks 3P to two decimals.
"""

import math
from fractions import Fraction as Fr

from mhb.figlib import FULL, figure

N2 = 36


def on(p):
    return p[1] ** 2 == p[0] ** 3 - N2 * p[0]


def add(p, q):
    if p[0] == q[0]:
        lam = (3 * p[0] ** 2 - N2) / (2 * p[1])
    else:
        lam = (q[1] - p[1]) / (q[0] - p[0])
    x3 = lam * lam - p[0] - q[0]
    return (x3, lam * (p[0] - x3) - p[1])


P = (Fr(-3), Fr(9))
T = [(Fr(0), Fr(0)), (Fr(6), Fr(0)), (Fr(-6), Fr(0))]
EIGHT = [(-3, 9), (-3, -9), (-2, 8), (-2, -8), (12, 36), (12, -36), (18, 72), (18, -72)]
got = {P, (P[0], -P[1])}
for t in T:
    s = add(P, t)
    got |= {s, (s[0], -s[1])}
assert got == {(Fr(u), Fr(v)) for u, v in EIGHT} and all(on(p) for p in got)
P2 = add(P, P)
P3 = add(P2, P)
assert P2 == (Fr(25, 4), Fr(-35, 8)) and on(P3)
assert round(float(P3[0]), 2) == -1.16 and round(float(P3[1]), 2) == -6.34


def oval(lo, hi, n=200):
    xs = [lo + (hi - lo) * (1 - math.cos(math.pi * k / n)) / 2 for k in range(n + 1)]
    top = [(u, math.sqrt(max(u ** 3 - N2 * u, 0))) for u in xs]
    return top + [(u, -v) for u, v in reversed(top)][1:]


def branch(lo, hi, n=200):
    xs = [lo + (hi - lo) * (1 - math.cos(math.pi * k / (2 * n))) for k in range(n + 1)]
    top = [(u, math.sqrt(max(u ** 3 - N2 * u, 0))) for u in xs]
    return [(u, -v) for u, v in reversed(top)] + top[1:]


ALT = ("The curve y^2 = x^3 - 36x for x from -6 to 19: an oval between x = -6 and x = 0 and a branch from x = 6 to "
       "the right. Eight hollow dots: (-3, 9) and (-3, -9) and (-2, 8) and (-2, -8) on the oval, (12, 36), (12, -36), "
       "(18, 72) and (18, -72) on the branch. Two filled dots: 2P at (25/4, -35/8) on the branch and 3P at about "
       "(-1.16, -6.34) on the oval. Crosses at (-6, 0), (0, 0) and (6, 0).")


@figure("t4-cnum-curve", size=(FULL, 2.9), aspect="auto", alt=ALT)
def curve(c):
    c.view(-8.6, 22.5, -88.0, 88.0)
    c.axes(-7.5, 20.5, -84.0, 84.0, xticks=(12, 18), yticks=(-72, -36, 36, 72), zero="", over=0.4)
    c.curve(oval(-6.0, 0.0))
    c.curve(branch(6.0, 19.0))
    for u in (-6, 0, 6):
        dx, dy = 0.28, 3.2
        c.segment((u - dx, -dy), (u + dx, dy), width=0.8)
        c.segment((u - dx, dy), (u + dx, -dy), width=0.8)
    for (u, v), w in zip(EIGHT, ["above left", "below left", "above", "below", "above left", "below left", "above left", "below left"]):
        c.point((u, v), hollow=True)
        c.label((u, v), rf"({u}, {v})", pos=w, size="footnotesize", gap=4.6 if u > 0 else 3.3)
    c.point((float(P2[0]), float(P2[1])), "2P", pos="below left", size="footnotesize")
    c.point((float(P3[0]), float(P3[1])), "3P", pos="below right", size="footnotesize")
    for u in (-6, 6):
        c.label((u, 0), str(u), pos="above left", size="footnotesize")

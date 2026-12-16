"""G1, Chapter 10, fig:metz-rudin. Part (b) of Rudin's proof of thm:metz-stone.

An open set U_beta is a smooth closed region. A centre c for beta has its dashed ball of radius 3r inside U_beta
and its small ball of radius r, shaded. A centre c' for a later index gamma lies outside U_beta, with its own small
ball. The program checks that the large ball lies in U_beta, that c' is outside, that d(c, c') >= 3r, and so that
the small balls are more than r apart; a double arrow marks this gap.
"""

import math

from mhb.figlib import FULL, figure

R = 0.4
C = (0.0, 0.0)
C2 = (2.45, -0.35)
UB = [(1.75 * math.cos(t) - 0.15 + 0.12 * math.cos(2 * t), 1.45 * math.sin(t) + 0.1 * math.sin(3 * t))
      for t in [2 * math.pi * k / 160 for k in range(160)]]


def inside(p, poly):
    x, y = p
    n, ins = len(poly), False
    for i in range(n):
        (x1, y1), (x2, y2) = poly[i], poly[(i + 1) % n]
        if (y1 > y) != (y2 > y) and x < x1 + (y - y1) * (x2 - x1) / (y2 - y1):
            ins = not ins
    return ins


def ring(c, r, m=90):
    return [(c[0] + r * math.cos(2 * math.pi * k / m), c[1] + r * math.sin(2 * math.pi * k / m)) for k in range(m)]


DIST = math.dist(C, C2)
assert all(inside(p, UB) for p in ring(C, 3 * R)) and not inside(C2, UB)
assert DIST >= 3 * R and DIST - 2 * R > R
U = ((C2[0] - C[0]) / DIST, (C2[1] - C[1]) / DIST)
P1 = (C[0] + R * U[0], C[1] + R * U[1])
P2 = (C2[0] - R * U[0], C2[1] - R * U[1])
ALT = ("A rounded region labelled U beta. Inside it a point c with a small shaded disc and a larger dashed circle "
       "of three times the radius, which stays inside the region. Outside the region a point c prime with its own "
       "small shaded disc. A double arrow between the two small discs is labelled greater than r.")


@figure("g1-metz-rudin", size=(FULL * 0.7, 2.0), alt=ALT)
def rudin(c):
    c.region(UB, color="muted", k=0.9, edge="ink")
    c.label((-1.3, 1.2), r"U_\beta", pos="above left", size="footnotesize")
    c.circle(C, 3 * R, color="muted", width=0.7, dash="dashed")
    c.label((C[0], C[1] - 3 * R), r"B(c, 3r)", pos="above", size="scriptsize", color="muted")
    for p, name in ((C, "c"), (C2, "c'")):
        c.region(ring(p, R), color="accent", k=0.6, edge="accent")
        c.point(p, r=1.3)
        c.label(p, name, pos="above", size="scriptsize", gap=1.5)
    c.arrow(P1, P2, color="ink", width=0.6, both=True)
    c.label((2.05, 0.22), "> r", pos="center", size="scriptsize")
    c.view(-2.1, 3.1, -1.6, 1.6)

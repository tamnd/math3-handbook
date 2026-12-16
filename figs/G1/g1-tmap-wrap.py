"""G1, Chapter 2, fig:tmap-wrap. The map w(t) = (cos 2 pi t, sin 2 pi t) from [0, 1) onto the circle.

w is a continuous bijection. The set U = [0, 1/4) is open in [0, 1), and its image is an arc that ends at w(0) =
(1, 0) and goes only one way from it. Each open arc around (1, 0) contains points w(t) with t near 1, which are not in
w(U), so w(U) is not open and the inverse of w is not continuous at (1, 0). The program checks that w is injective on
a grid and that the points w(1 - 1/n) tend to (1, 0).
"""

import math

from mhb.figlib import FULL, figure


def w(t):
    return (math.cos(2 * math.pi * t), math.sin(2 * math.pi * t))


GRID = [k / 400 for k in range(400)]
assert len({(round(w(t)[0], 9), round(w(t)[1], 9)) for t in GRID}) == len(GRID)
E = 0.25
TN = [1 - 1 / n for n in (5, 8, 14)]
assert math.dist(w(TN[-1]), (1, 0)) < 0.5
L = 2.2                                     # the drawn length of [0, 1)
CX = 4.7
ALT = ("On the left, a segment from 0 to 1 with a filled dot at 0 and a hollow dot at 1; the piece from 0 to 1/4 is "
       "drawn thick and labelled U, and a few dots crowd towards 1. An arrow labelled w leads to a circle on the "
       "right. The image of U is a thick arc that starts at the point (1, 0) and goes counterclockwise. The images "
       "of the dots near 1 lie on the circle just below (1, 0), outside the thick arc.")


@figure("g1-tmap-wrap", size=(FULL, 1.8), alt=ALT)
def wrap(c):
    c.view(-0.3, CX + 1.6, -1.25, 1.25)
    c.segment((0, 0), (L, 0), color="ink", width=1.0)
    c.segment((0, 0), (E * L, 0), color="accent", width=2.6)
    c.point((0, 0), r=1.6)
    c.point((L, 0), r=1.6, hollow=True)
    c.label((0, 0), "0", pos="below", size="footnotesize", gap=3)
    c.label((L, 0), "1", pos="below", size="footnotesize", gap=3)
    c.label((E * L / 2, 0), "U", pos="above", size="footnotesize", color="accent", gap=3)
    for t in TN:
        c.point((t * L, 0), r=1.3, color="muted")
    c.arrow((L + 0.3, 0.25), (CX - 1.3, 0.25), width=0.6, label="w", pos="above", at=0.5)
    c.circle((CX, 0), 1.0, color="ink", width=1.0)
    arc = [(CX + w(E * k / 40)[0], w(E * k / 40)[1]) for k in range(41)]
    c.path(arc, color="accent", width=2.6)
    c.point((CX + 1, 0), r=1.6)
    c.label((CX + 1, 0), "w(0)", pos="right", size="footnotesize", gap=3)
    c.label(arc[-1], "w(U)", pos="above right", size="footnotesize", color="accent", gap=2)
    for t in TN:
        x, y = w(t)
        c.point((CX + x, y), r=1.3, color="muted")

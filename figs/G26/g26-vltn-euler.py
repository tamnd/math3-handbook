"""G26, Chapter 12, fig:vltn-euler. The Euler characteristic of two unions of convex bodies.

Panel (a): three discs of radius 1 with centres at the corners of an equilateral triangle of side d = 1.9. Since
d < 2, each two discs meet; since the circumradius d / sqrt(3) exceeds 1, no point lies in all three. So chi = 3 - 3.
Panel (b): the union A of K1 = conv{(0, 0), (0.6, 0), (-0.4, 2), (-1, 2)} and its mirror image K2 about x = 0.3. The
section at height t is one interval for t <= 0.6 and two for 0.6 < t <= 2. The jumps f(t) - f(t+) are 2 at t = 2 and
-1 at t = 0.6, so the sweep formula gives chi(A) = 1. The program checks these facts.
"""

import math

from mhb.figlib import FULL, figure, tint

D = 1.9
assert D < 2 and D / math.sqrt(3) > 1
CEN = [(0.0, 0.0), (D, 0.0), (D / 2, D * math.sqrt(3) / 2)]

K1 = [(0.0, 0.0), (0.6, 0.0), (-0.4, 2.0), (-1.0, 2.0)]
K2 = [(0.6 - x, y) for (x, y) in K1]


def pieces(t):
    """The number of pieces of the section of A at the height t, 0 <= t <= 2."""
    i1 = (-0.5 * t, 0.6 - 0.5 * t)
    i2 = (0.5 * t, 0.6 + 0.5 * t)
    return 1 if i2[0] <= i1[1] + 1e-12 else 2


assert pieces(0.3) == 1 and pieces(0.6) == 1 and pieces(0.61) == 2 and pieces(2.0) == 2
jumps = {2.0: pieces(2.0) - 0, 0.6: pieces(0.6) - pieces(0.6 + 1e-6)}
assert math.isclose(sum(jumps.values()), 1)

ALT = ("Two panels. Left: three overlapping discs D1, D2, D3 around a small gap in the middle that none of them "
       "covers. Right: a V-shaped set made of two slanted bars that overlap near the bottom, with two dashed "
       "horizontal lines: at the top the section has two pieces and the jump is 2, and at the height where the bars "
       "separate the jump is -1.")


@figure("g26-vltn-euler", size=(FULL, 2.2), panels=2, share=False, ratios=(1.0, 1.15), alt=ALT)
def eulerfig(a, b):
    a.view(-1.3, D + 1.3, -1.3, D * math.sqrt(3) / 2 + 1.3)
    for cen in CEN:
        a.circle(cen, 1.0, color="ink", width=0.8, fill=tint("accent", 0.8), opacity=0.5)
    a.label((-0.75, -0.75), "D_1", pos="below left", size="footnotesize")
    a.label((D + 0.75, -0.75), "D_2", pos="below right", size="footnotesize")
    a.label((D / 2, D * math.sqrt(3) / 2 + 1.0), "D_3", pos="above", size="footnotesize")

    b.view(-1.2, 4.0, -0.3, 2.4)
    b.region(K1, color="accent", k=0.7, edge="ink")
    b.region(K2, color="accent", k=0.7, edge="ink")
    for t in (2.0, 0.6):
        b.segment((-1.15, t), (1.9, t), color="muted", width=0.4, dash="dashed")
    b.label((1.95, 2.0), r"f(t) - f(t+) = 2", pos="right", size="footnotesize")
    b.label((1.95, 0.6), r"f(t) - f(t+) = -1", pos="right", size="footnotesize")
    b.label((-0.65, 1.3), "K_1", pos="left", size="footnotesize", gap=6.0)
    b.label((1.25, 1.3), "K_2", pos="right", size="footnotesize", gap=6.0)

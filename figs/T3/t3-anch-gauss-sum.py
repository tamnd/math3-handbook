"""T3, Chapter 4, fig:anch-gauss-sum. The terms of the Gauss sum of the character modulo 13 with chi(2) = i.

The program checks that the path of twelve terms ends on the circle with the radius sqrt(13)."""

import math

from _anch import by_powers, e
from mhb.figlib import figure

CHI = by_powers(13, 2, 1j)
P = [0j]
for n in range(1, 13):
    P.append(P[-1] + CHI[n] * e(n / 13))
assert abs(abs(P[-1]) - math.sqrt(13)) < 1e-12
PTS = [(z.real, z.imag) for z in P]
ALT = ("A path of twelve arrows of the same length that begins at the center of a dashed half circle. The arrows are "
       "numbered from 1 to 12. The path turns to the left, crosses itself once and ends at a point on the circle.")


@figure("t3-anch-gauss-sum", size=(3.6, 2.3), alt=ALT)
def gauss_sum(c):
    r = math.sqrt(13)
    c.arc((0, 0), r, 0, 180, color="ink", width=0.7, dash="dashed")
    c.segment((0, 0), PTS[-1], color="muted", width=0.6)
    for n in range(1, 13):
        p, q = PTS[n - 1], PTS[n]
        c.arrow(p, q, color="accent", width=1.0)
        m, d = ((p[0] + q[0]) / 2, (p[1] + q[1]) / 2), (q[0] - p[0], q[1] - p[1])
        c.label((m[0] - 0.24 * d[1], m[1] + 0.24 * d[0]), str(n), pos="center", size="scriptsize", gap=0)
    c.point((0, 0), color="ink", r=1.7)
    c.point(PTS[-1], color="ink", r=1.9)

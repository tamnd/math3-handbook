"""N9, Chapter 3, fig:plp-hopf. The ring and the barrier in the proof of Hopf's lemma.

(b) is the case u = x_1 in the plane with R = 1 and z = (1, 0), along the radius to z. Here u - u(z) = r - 1, and
v(r) = exp(-alpha r^2) - exp(-alpha) with alpha = 4.5. On the inner circle u - u(z) <= -1/2, so eta = 1.59 is allowed
if eta v(1/2) <= 1/2. The program checks this, the sign of Delta v on the ring, and u - u(z) + eta v <= 0 on it.
"""

import math

from mhb.figlib import FULL, figure

ALPHA, ETA = 4.5, 1.59


def v(r):
    return math.exp(-ALPHA * r * r) - math.exp(-ALPHA)


assert ETA * v(0.5) <= 0.5 < 1.6 * v(0.5)
for i in range(101):
    r = 0.5 + i / 200
    assert 4 * ALPHA ** 2 * r * r - 4 * ALPHA > 0               # the bracket of Delta v, with n = 2
    assert r - 1 + ETA * v(r) <= 1e-12
SLOPE = 2 * ETA * ALPHA * math.exp(-ALPHA)
assert round(SLOPE, 3) == 0.159 and abs((v(1 - 1e-6) - v(1)) / 1e-6 * ETA - SLOPE) < 1e-4

ALT = ("Two panels. Left: two circles with the same center and the radii R/2 and R. The ring A between them is shaded. "
       "At the right end z of the outer circle an arrow nu points outward. Right: two graphs over the radius from 1/2 "
       "to 1. The straight graph of u - u(z) lies below the bent graph of -eta v. Both reach 0 at z.")


def ring(r, n=144):
    return [(r * math.cos(2 * math.pi * k / n), r * math.sin(2 * math.pi * k / n)) for k in range(n)]


@figure("n9-plp-hopf", size=(FULL * 0.95, 2.2), panels=2, share=False, aspect="equal", alt=ALT)
def hopf(left, right):
    left.region(ring(1), color="series2", k=0.85)
    left.path(ring(0.5), closed=True, color="ink", width=0.7, fill="white")
    left.circle((0, 0), 1, color="ink", width=0.9)
    left.point((0, 0), color="ink", r=1.3)
    q = (0.5 * math.cos(2.3), 0.5 * math.sin(2.3))
    left.segment((0, 0), q, color="muted", width=0.5)
    left.label((q[0] * 0.5, q[1] * 0.5), r"\frac R2", pos="above right", size="scriptsize", gap=1)
    left.label((0, -0.75), "A", pos="center", size="footnotesize")
    left.arrow((1, 0), (1.45, 0), color="series2")
    left.label((1.45, 0), r"\nu", pos="above", size="footnotesize", color="series2")
    left.point((1, 0), label="z", pos="left", size="footnotesize")
    left.caption = "the ring"
    right.view(0.38, 1.13, -0.56, 0.09)
    right.path([(0.45, 0), (1.09, 0)], color="ink", width=0.5, arrow="->")
    right.label((1.09, 0), "r", pos="right", size="scriptsize", gap=2)
    right.path([(0.5, -0.5), (0.5, 0)], color="ink", width=0.5)
    right.label((0.5, 0), r"\frac12", pos="above", size="scriptsize", gap=3)
    right.label((1, 0), "1", pos="above", size="scriptsize", gap=3)
    right.path([(0.5, -0.5), (1, 0)], color="series1", width=1.0)
    right.path([(0.5 + i / 200, -ETA * v(0.5 + i / 200)) for i in range(101)], color="series2", width=1.0)
    right.label((0.64, -ETA * v(0.64)), r"-\eta v", pos="above left", size="scriptsize", color="series2", gap=3)
    right.label((0.8, -0.2), "u - u(z)", pos="below right", size="scriptsize", color="series1", gap=3)
    right.point((1, 0), color="ink")
    right.caption = "along the radius to $z$"

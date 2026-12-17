"""N10, Chapter 6, fig:rotn-order. The orbit of 0 under a map of the Arnold family with an irrational rotation
number keeps the order of the orbit of the rotation (prop:rotn-order).

The program finds omega with K = 0.9 by bisection so that rho(F_{omega, 0.9}) is the golden ratio
(sqrt 5 - 1)/2 = 0.6180 (orbits of 20000 steps, error below 10^-4), gets omega = 0.6084, and checks that the first
12 points x_j of the orbit of 0 under f and the 12 points j rho mod 1 come in the same cyclic order.
"""

import math

from n10rotn import GOLDEN, arnold, rotation_number

from mhb.figlib import FULL, figure, style

K = 0.9
lo, hi = 0.55, 0.7
for _ in range(40):
    mid = (lo + hi) / 2
    lo, hi = (mid, hi) if rotation_number(arnold(mid, K), 20000) < GOLDEN else (lo, mid)
OMEGA = (lo + hi) / 2
assert abs(OMEGA - 0.6084) < 5e-5, OMEGA
assert abs(rotation_number(arnold(OMEGA, K), 10**5) - GOLDEN) < 1e-4
F = arnold(OMEGA, K)
N = 12
XS = [0.0]
for _ in range(N - 1):
    XS.append(float(F(XS[-1]) % 1))
RS = [(j * GOLDEN) % 1 for j in range(N)]
assert sorted(range(N), key=lambda j: XS[j]) == sorted(range(N), key=lambda j: RS[j])

ALT = ("Two circles side by side, each with twelve dots numbered 0 to 11. The dots on the left circle are unevenly "
       "spaced, those on the right are spread in the pattern of a rotation; read counterclockwise from the dot 0 at "
       "the right of each circle, the numbers come in the same order on both.")


def ring(c, pts):
    c.view(-1.6, 1.6, -1.6, 1.6)
    c.circle((0, 0), 1, color="muted", width=style.CONSTR)
    for j, x in enumerate(pts):
        t = 2 * math.pi * x
        u = (math.cos(t), math.sin(t))
        c.point(u, color="accent", r=1.6)
        near = any(min(abs(x - y), 1 - abs(x - y)) < 0.03 for y in pts[:j])
        r = 1.42 if near else 1.22
        c.label((r * u[0], r * u[1]), str(j), pos="center", size="footnotesize")


@figure("n10-rotn-order", size=(FULL, 2.4), panels=2, alt=ALT)
def order(a, b):
    ring(a, XS)
    a.caption = "the orbit of $f$"
    ring(b, RS)
    b.caption = "the orbit of $R_\\rho$"

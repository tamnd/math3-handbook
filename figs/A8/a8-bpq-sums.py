"""A8, Chapter 7, fig:bpq-sums. The fifteen sums of two fifth roots of unity.

The program forms zeta^a + zeta^b for 0 <= a <= b <= 4. It checks that the 15 sums are distinct, that the five
with a = b have absolute value 2, the five with b = a + 1 (mod 5) have absolute value phi = (1 + sqrt 5)/2, and the
five with b = a + 2 (mod 5) have absolute value phi - 1. It checks that each sum is a root of a monic polynomial
with integer coefficients: the product of x - sigma(s) over the four powers sigma: zeta -> zeta^j, rounded.
"""

import cmath
import math

import numpy as np

from mhb.figlib import figure

Z = [cmath.exp(2j * math.pi * k / 5) for k in range(5)]
PHI = (1 + math.sqrt(5)) / 2
SUMS = {(a, b): Z[a] + Z[b] for a in range(5) for b in range(a, 5)}
assert len(SUMS) == 15
assert all(abs(u - v) > 1e-6 for p, u in SUMS.items() for q, v in SUMS.items() if p != q)
KIND = {}
for (a, b), s in SUMS.items():
    d = min((b - a) % 5, (a - b) % 5)
    KIND[(a, b)] = d
    assert math.isclose(abs(s), (2, PHI, PHI - 1)[d], abs_tol=1e-12)
assert sorted(list(KIND.values()).count(d) for d in range(3)) == [5, 5, 5]
for (a, b) in SUMS:
    roots = [Z[(j * a) % 5] + Z[(j * b) % 5] for j in range(1, 5)]
    coeffs = np.poly(roots)
    assert np.allclose(coeffs.imag, 0) and np.allclose(coeffs.real, np.round(coeffs.real), atol=1e-9)

ALT = ("The unit circle with the five fifth roots of unity as hollow dots, and three dashed circles about 0 of radii "
       "2, phi and phi minus 1. Fifteen filled dots: five on the circle of radius 2 at twice the roots, five on the "
       "circle of radius phi at the sums of neighboring roots, and five on the circle of radius phi minus 1 at the "
       "sums of roots two steps apart.")

COL = ("series1", "series2", "series3")


@figure("a8-bpq-sums", size=(3.7, 2.9), alt=ALT)
def sums(c):
    c.circle((0, 0), 1, color="muted", width=0.5)
    for r, d in ((2, 0), (PHI, 1), (PHI - 1, 2)):
        c.circle((0, 0), r, color=COL[d], width=0.5, dash="dashed")
    c.segment((-2.3, 0), (2.3, 0), color="light", width=0.4)
    c.segment((0, -2.3), (0, 2.3), color="light", width=0.4)
    for z in Z:
        c.point((z.real, z.imag), color="ink", hollow=True, r=1.8)
    for p, s in SUMS.items():
        c.point((s.real, s.imag), color=COL[KIND[p]], r=2.0)
    c.label((2.0, 0), "2", pos="below right", size="footnotesize", color=COL[0], gap=3)
    ang = math.radians(72)
    c.label((PHI * math.cos(ang), PHI * math.sin(ang)), r"\varphi", pos="right", size="footnotesize",
            color=COL[1], halo=True)
    c.label((0, 0), r"\varphi-1", pos="center", size="footnotesize", color=COL[2])
    c.label((1, 0), "1", pos="above right", size="footnotesize", gap=2)

"""N8, Chapter 5, fig:ftr-inversion. Truncated inversion integrals of 2/(1 + 4 pi^2 xi^2), R = 1 and R = 4.

I_R(x) = integral over [-R, R] of 2/(1 + 4 pi^2 xi^2) cos(2 pi x xi) d xi, drawn on [-2, 2] for R = 1 (dotted) and
R = 4 (dashed) with the limit e^{-|x|} (solid). I_R(0) = (2/pi) arctan(2 pi R) = 0.8995 and 0.9747. The program
computes I_R by the midpoint rule with 4000 points, checks I_R(0) against the arctan formula, and checks that
I_R(x) stays within 0.11 (R = 1) and 0.03 (R = 4) of e^{-|x|} for 0.5 <= |x| <= 2.
"""

import math

from mhb.figlib import FULL, figure

PI = math.pi


def g(xi):
    return 2 / (1 + 4 * PI * PI * xi * xi)


def inv(R, x, m=4000):
    h = 2 * R / m
    return sum(g(-R + (k + 0.5) * h) * math.cos(2 * PI * x * (-R + (k + 0.5) * h)) for k in range(m)) * h


for R, v in ((1, 0.8995), (4, 0.9747)):
    assert abs(inv(R, 0) - 2 / PI * math.atan(2 * PI * R)) < 1e-6
    assert round(2 / PI * math.atan(2 * PI * R), 4) == v
for R, tol in ((1, 0.11), (4, 0.03)):
    assert all(abs(inv(R, x) - math.exp(-abs(x))) < tol for x in (0.5 + 0.05 * k for k in range(31)))

ALT = ("The peak e^-|x| on [-2, 2] (solid) with two smooth approximations: a dotted one for R = 1, rounded at the "
       "top with value 0.8995 at 0, and a dashed one for R = 4, closer, with value 0.9747 at 0. Away from 0 both "
       "follow the peak with small ripples.")


@figure("n8-ftr-inversion", size=(FULL * 0.85, 1.9), aspect="auto", alt=ALT)
def inversion(c):
    c.axes(-2.1, 2.1, 0, 1.1, xlabel="x", ylabel="", xticks=[-2, -1, 1, 2], yticks=[1], origin=(-2.1, 0), over=0.12)
    c.function(lambda x: math.exp(-abs(x)), -2, 2, n=401, color="series1", width=0.9)
    c.function(lambda x: inv(1, x, 1000), -2, 2, n=200, color="series2", width=0.9, dash="dotted")
    c.function(lambda x: inv(4, x, 2000), -2, 2, n=300, color="series3", width=0.9, dash="dashed")

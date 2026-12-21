"""N8, Chapter 5, fig:ftr-opening. The scaled coefficients L c_n of e^{-|x|} settle on 2/(1 + 4 pi^2 xi^2).

The series of period L of e^{-|x|} on [-L/2, L/2] has L c_n = (1 - (-1)^n e^{-L/2}) 2/(1 + 4 pi^2 xi^2) at xi = n/L.
The points are drawn for |xi| <= 1.25: eleven points (n = -5, ..., 5) for L = 4 and 41 points for L = 16. The values
at n = 0 are 2(1 - e^{-2}) = 1.7293 and 2(1 - e^{-8}) = 1.9993; the factor for even n and L = 4 is 1 - e^{-2} =
0.8647. The program computes L c_n by the midpoint rule with 40000 points and checks it against the formula.
"""

import cmath
import math

from mhb.figlib import FULL, figure

PI = math.pi


def hat(xi):
    return 2 / (1 + 4 * PI * PI * xi * xi)


def coeff(L, n, m=40000):
    h = L / m
    return sum(math.exp(-abs(x)) * cmath.exp(-2j * PI * n * x / L)
               for x in (-L / 2 + (k + 0.5) * h for k in range(m))) * h


def closed(L, n):
    return (1 - (-1) ** n * math.exp(-L / 2)) * hat(n / L)


for L in (4, 16):
    for n in (0, 1, 2, 5):
        assert abs(coeff(L, n) - closed(L, n)) < 1e-6
assert round(closed(4, 0), 4) == 1.7293 and round(closed(16, 0), 4) == 1.9993
assert round(1 - math.exp(-2), 4) == 0.8647
POINTS = {L: [(n / L, closed(L, n)) for n in range(-5 * L // 4, 5 * L // 4 + 1)] for L in (4, 16)}
assert len(POINTS[4]) == 11 and len(POINTS[16]) == 41

ALT = ("Two panels with the bell shaped curve 2/(1 + 4 pi^2 xi^2), of height 2 at 0, over xi from -1.25 to 1.25. "
       "Left, L = 4: eleven points at the multiples of 1/4, alternately a little below and a little above the curve. "
       "Right, L = 16: 41 points, four times as dense, lying on the curve.")


@figure("n8-ftr-opening", size=(FULL * 0.95, 2.0), panels=2, share=False, aspect="auto", alt=ALT)
def opening(left, right):
    for c, L in ((left, 4), (right, 16)):
        c.axes(-1.3, 1.3, 0, 2.1, xlabel=r"\xi", ylabel="", xticks=[-1, 1], yticks=[1, 2], origin=(-1.3, 0), over=0.15)
        c.function(hat, -1.3, 1.3, n=300, color="series1", width=0.8)
        for p in POINTS[L]:
            c.point(p, r=1.2, color="series2")
        c.caption = f"$L = {L}$"

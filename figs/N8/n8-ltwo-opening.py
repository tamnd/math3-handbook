"""N8, Chapter 3, fig:ltwo-opening. How the energy of the triangle wave |theta| is shared among its harmonics.

The triangle wave f(theta) = |theta| on (-pi, pi) has f^(0) = pi/2 and f^(n) = -2/(pi n^2) for odd n, 0 for even n != 0.
So |f^(0)|^2 = pi^2/4 = 2.4674 and |f^(+-1)|^2 = 4/pi^2 = 0.4053. The energy of f is (1/2pi) int theta^2 = pi^2/3 =
3.2899, and the partial energies sum_{|n| <= N} |f^(n)|^2 increase to it (Parseval). The program checks the
coefficients by a midpoint rule with 20000 points, the three numbers, and the limit of the partial energies.
"""

import cmath
import math

from mhb.figlib import FULL, figure

PI = math.pi
M = 20000
MID = [-PI + (i + 0.5) * 2 * PI / M for i in range(M)]


def coeff(n):
    return sum(abs(t) * cmath.exp(-1j * n * t) for t in MID) / M


def exact(n):
    if n == 0:
        return PI / 2
    return -2 / (PI * n * n) if n % 2 else 0.0


for n in range(0, 8):
    assert abs(coeff(n) - exact(n)) < 1e-6
E = {n: exact(n) ** 2 for n in range(-7, 8)}
assert round(E[0], 4) == 2.4674 and round(E[1], 4) == 0.4053 and E[2] == 0
ENERGY = PI ** 2 / 3
assert round(ENERGY, 4) == 3.2899
assert abs(sum(abs(t) ** 2 for t in MID) / M - ENERGY) < 1e-6
PART = [sum(exact(n) ** 2 for n in range(-N, N + 1)) for N in range(10)]
assert all(PART[i] <= PART[i + 1] < ENERGY for i in range(9))
assert abs(sum(exact(n) ** 2 for n in range(-20001, 20002)) - ENERGY) < 1e-9

ALT = ("Two panels. Left: bars of the energies of the harmonics of the triangle wave for n from -7 to 7. The bar at 0 "
       "has height pi^2/4, about 2.47; the bars at -1 and 1 have height about 0.41; the bars at -3, 3, -5, 5, -7, 7 "
       "are barely visible and the even bars are 0. Right: the energy of the partial sums for N = 0 to 9, dots that "
       "rise from 2.47 and level off under a dashed line at pi^2/3, about 3.29.")


@figure("n8-ltwo-opening", size=(FULL * 0.95, 2.1), panels=2, share=False, aspect="auto", alt=ALT)
def opening(left, right):
    left.axes(-8.6, 7.8, 0, 2.7, xlabel="n", ylabel="", xticks=[-7, -1, 0, 1, 7], yticks=[E[1], E[0]],
              yticklabels=[r"\tfrac{4}{\pi^2}", r"\tfrac{\pi^2}{4}"], over=0.6, zero="", origin=(-8.6, 0))
    for n in range(-7, 8):
        if E[n] > 0:
            left.segment((n, 0), (n, E[n]), color="series1", width=2.4)
        left.point((n, E[n]), r=1.1, color="series1")
    left.caption = r"$|\hat f(n)|^2$"
    right.axes(-0.6, 9.4, 2.4, 3.42, xlabel="N", ylabel="", xticks=[0, 3, 6, 9], xticklabels=["0", "3", "6", "9"],
               yticks=[E[0], ENERGY], yticklabels=[r"\tfrac{\pi^2}{4}", r"\tfrac{\pi^2}{3}"], over=0.4, zero="",
               origin=(-0.6, 2.4))
    right.segment((-0.6, ENERGY), (9.4, ENERGY), color="muted", width=0.7, dash="dashed")
    for N in range(10):
        right.point((N, PART[N]), r=1.3, color="series2")
    right.caption = r"$\sum_{|n| \le N} |\hat f(n)|^2$"

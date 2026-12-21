"""N8, Chapter 3, fig:ltwo-herglotz. The positive definite sequence c_n = (1 - |n|/4)^+ and its density F_3.

The sequence c_n = (1 - |n|/4)^+ equals F_3^(n), the coefficients of the Fejer kernel
F_3(theta) = sum_{|n| <= 3} (1 - |n|/4) e^(i n theta) = (1/4) sin^2(2 theta)/sin^2(theta/2) >= 0. So F_3(0) = 4 and
F_3 vanishes at +-pi/2 and pi. The program checks the closed form against the sum, the zeros, F_3 >= 0, and the
coefficients of F_3 by a midpoint rule.
"""

import cmath
import math

from mhb.figlib import FULL, figure

PI = math.pi


def c(n):
    return max(0.0, 1 - abs(n) / 4)


def F3(t):
    return sum(c(n) * math.cos(n * t) for n in range(-3, 4))


def closed(t):
    return 4.0 if t == 0 else math.sin(2 * t) ** 2 / (4 * math.sin(t / 2) ** 2)


M = 20000
MID = [-PI + (i + 0.5) * 2 * PI / M for i in range(M)]
assert all(abs(F3(t) - closed(t)) < 1e-12 for t in MID[::97])
assert abs(F3(0) - 4) < 1e-12
assert all(abs(F3(t)) < 1e-12 for t in (PI / 2, -PI / 2, PI))
assert min(F3(t) for t in MID) > -1e-12
for n in range(-6, 7):
    assert abs(sum(F3(t) * cmath.exp(-1j * n * t) for t in MID) / M - c(n)) < 1e-12

ALT = ("Two panels. Left: stems at the integers n from -6 to 6 with heights 1 - |n|/4: 1 at 0, then 3/4, 1/2, 1/4 "
       "on each side and 0 for |n| >= 4, a tent. Right: the Fejer kernel F_3 on the interval from -pi to pi, a peak "
       "of height 4 at 0, touching 0 at -pi/2 and pi/2 with small bumps beyond, and 0 again at the ends.")


@figure("n8-ltwo-herglotz", size=(FULL * 0.95, 1.9), panels=2, share=False, aspect="auto", alt=ALT)
def herglotz(left, right):
    left.axes(-7.2, 6.8, 0, 1.15, xlabel="n", ylabel="", xticks=[-6, -4, 0, 4, 6], yticks=[0.5, 1],
              yticklabels=[r"\tfrac12", "1"], over=0.5, zero="", origin=(-7.2, 0))
    for n in range(-6, 7):
        if c(n) > 0:
            left.segment((n, 0), (n, c(n)), color="series1", width=0.8)
        left.point((n, c(n)), r=1.1, color="series1", hollow=c(n) == 0)
    left.caption = r"$c_n = (1 - |n|/4)^{+}$"
    right.axes(-PI - 0.1, PI + 0.5, 0, 4.4, xlabel=r"\theta", ylabel="", xticks=[-PI, -PI / 2, PI / 2, PI],
               xticklabels=[r"-\pi", r"-\tfrac{\pi}{2}", r"\tfrac{\pi}{2}", r"\pi"], yticks=[2, 4], over=0.3, halo=("y4",))
    right.function(F3, -PI, PI, n=600, color="series2", width=1.0)
    right.caption = r"$F_3$"

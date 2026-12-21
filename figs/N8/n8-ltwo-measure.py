"""N8, Chapter 3, fig:ltwo-measure. The measure delta_0 + delta_{pi/2} and the moduli of its coefficients.

The Fourier-Stieltjes coefficients of mu = delta_0 + delta_{pi/2} are mu^(n) = 1 + e^(-i n pi/2) = 1 + (-i)^n, with
moduli 2, sqrt 2, 0, sqrt 2 for n = 0, 1, 2, 3 mod 4. The program checks these values for |n| <= 12.
"""

import cmath
import math

from mhb.figlib import FULL, figure

PI = math.pi


def mu_hat(n):
    return 1 + cmath.exp(-1j * n * PI / 2)


R2 = math.sqrt(2)
for n in range(-12, 13):
    assert abs(mu_hat(n) - (1 + (-1j) ** n)) < 1e-12
    assert abs(abs(mu_hat(n)) - (2, R2, 0, R2)[n % 4]) < 1e-12

ALT = ("Two panels. Left: on the interval from -pi to pi, two vertical arrows of height 1, at 0 and at pi/2, the two "
       "atoms of the measure. Right: stems at the integers n from -12 to 12 with heights 2, sqrt 2, 0, sqrt 2 "
       "repeating with period 4; they do not get smaller as |n| grows.")


@figure("n8-ltwo-measure", size=(FULL * 0.95, 1.9), panels=2, share=False, aspect="auto", alt=ALT)
def measure(left, right):
    left.axes(-PI - 0.1, PI + 0.5, 0, 1.3, xlabel=r"\theta", ylabel="", xticks=[-PI, PI / 2, PI],
              xticklabels=[r"-\pi", r"\tfrac{\pi}{2}", r"\pi"], yticks=[1], over=0.2)
    for a in (0.0, PI / 2):
        left.arrow((a, 0), (a, 1), color="series1", width=1.2)
    left.caption = r"$\mu = \delta_0 + \delta_{\pi/2}$"
    right.axes(-13.5, 13, 0, 2.3, xlabel="n", ylabel="", xticks=[-12, -4, 0, 4, 12], yticks=[R2, 2],
               yticklabels=[r"\sqrt2", "2"], over=0.8, zero="", origin=(-13.5, 0))
    for n in range(-12, 13):
        h = abs(mu_hat(n))
        if h > 1e-9:
            right.segment((n, 0), (n, h), color="series2", width=0.8)
        right.point((n, h), r=1.1, color="series2", hollow=h < 1e-9)
    right.caption = r"$|\hat\mu(n)|$"

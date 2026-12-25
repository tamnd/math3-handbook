"""N8, Chapter 8, fig:tdis-comb. The comb of 2Z and its transform, half the comb of Z/2.

A unit mass is an arrow of height 1. For L = aZ, vol(L) = a and the dual lattice is Z/a, so for a = 2 the masses of the
transform are 1/2 at the multiples of 1/2. The program checks the formula on the Gaussian phi(x) = e^(-pi (x-0.3)^2),
whose transform has the real part e^(-pi xi^2) cos(0.6 pi xi).
"""

import math

from mhb.figlib import FULL, figure

PI = math.pi
A = 2.0
LHS = sum(math.exp(-PI * (A * k) ** 2) * math.cos(0.6 * PI * A * k) for k in range(-20, 21))
RHS = sum(math.exp(-PI * (k / A - 0.3) ** 2) for k in range(-40, 41)) / A
assert abs(LHS - RHS) < 1e-12

ALT = ("Two panels. Left: vertical arrows of height 1 at -4, -2, 0, 2 and 4 on the x axis. Right: vertical arrows of "
       "height 1/2 at all multiples of 1/2 from -4 to 4 on the frequency axis.")


@figure("n8-tdis-comb", size=(FULL * 0.95, 1.5), panels=2, share=False, aspect="auto", alt=ALT)
def comb(left, right):
    left.axes(-4.5, 4.5, 0, 1.2, xlabel="x", ylabel="", xticks=[-4, -2, 0, 2, 4], yticks=[1], over=0.35,
              origin=(-4.5, 0))
    right.axes(-4.5, 4.5, 0, 1.2, xlabel=r"\xi", ylabel="", xticks=[-4, -2, 0, 2, 4], yticks=[0.5, 1],
               yticklabels=[r"\frac12", "1"], over=0.35, origin=(-4.5, 0))
    for k in range(-2, 3):
        left.arrow((A * k, 0), (A * k, 1), color="accent", width=1.2)
    for k in range(-8, 9):
        right.arrow((k / A, 0), (k / A, 1 / A), color="accent", width=1.0)

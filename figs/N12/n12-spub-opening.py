"""N12, Chapter 4, fig:spub-opening. The symbol of -d^2/dx^2 and a spectral projection.

(a) The symbol 4 pi^2 xi^2 for |xi| <= 1.6. The interval Omega = [20, 60] is marked on the vertical axis, and its
preimage, the two intervals sqrt(20)/(2 pi) <= |xi| <= sqrt(60)/(2 pi), is shaded on the xi axis. (b) The multiplier
chi_Omega(4 pi^2 xi^2) of E(Omega), the indicator of that preimage. The program checks the endpoints of the preimage
and that the symbol maps them to 20 and 60.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

LO, HI = 20.0, 60.0
A, B = math.sqrt(LO) / (2 * math.pi), math.sqrt(HI) / (2 * math.pi)
XMAX = 1.6


def symbol(xi):
    return 4 * math.pi ** 2 * xi * xi


def indicator(xi):
    return 1.0 if LO <= symbol(xi) <= HI else 0.0


assert abs(A - 0.7118) < 1e-4 and abs(B - 1.2328) < 1e-4
assert abs(symbol(A) - LO) < 1e-9 and abs(symbol(-B) - HI) < 1e-9
assert indicator(1.0) == 1 and indicator(-1.0) == 1 and indicator(0.5) == 0 and indicator(1.4) == 0
assert symbol(XMAX) < 105

ALT = ("Two panels. Left: the parabola 4 pi^2 xi^2 over xi from -1.6 to 1.6. The interval from 20 to 60 is marked on "
       "the vertical axis; dashed lines from its ends meet the parabola and drop to the xi axis, where two shaded "
       "intervals, from about 0.71 to 1.23 and from -1.23 to -0.71, form the preimage. Right: the indicator of that "
       "preimage, a function equal to 1 on the two intervals and 0 elsewhere.")


@figure("n12-spub-opening", size=(FULL, 1.9), panels=2, aspect="auto", share=False, alt=ALT)
def opening(a, b):
    a.axes(-XMAX, XMAX, 0, 105, xlabel=r"\xi", ylabel="", xticks=[-1, 1], yticks=[20, 60, 100], bare=("y20", "y60"))
    for y in (LO, HI):
        a.label((0, y), f"{y:g}", pos="above left", size="footnotesize")
    for s in (-1, 1):
        lo, hi = sorted((s * A, s * B))
        a.region([(lo, 0), (hi, 0), (hi, 6), (lo, 6)], color="accent", k=0.6)
    a.function(symbol, -XMAX, XMAX, n=200, color="accent")
    a.path([(0, LO), (0, HI)], color="accent", width=2.2)
    for s in (-1, 1):
        for x, y in ((A, LO), (B, HI)):
            a.helper((0, y), (s * x, y))
            a.helper((s * x, y), (s * x, 0))
        a.path([(s * A, 0), (s * B, 0)], color="accent", width=2.2)
    a.label((0, 40), r"\Omega", pos="left", size="footnotesize")
    b.axes(-XMAX, XMAX, 0, 1.25, xlabel=r"\xi", ylabel="", xticks=[-1, 1], yticks=[1])
    for s in (-1, 1):
        lo, hi = sorted((s * A, s * B))
        b.region([(lo, 0), (hi, 0), (hi, 1), (lo, 1)], color="accent", k=0.8)
        b.path([(lo, 1), (hi, 1)], color="accent", width=1.2)
        b.point((lo, 1), color="accent", r=1.5)
        b.point((hi, 1), color="accent", r=1.5)
    b.path([(-XMAX, 0), (-B, 0)], color="accent", width=1.2)
    b.path([(-A, 0), (A, 0)], color="accent", width=1.2)
    b.path([(B, 0), (XMAX, 0)], color="accent", width=1.2)
    a.caption = r"the symbol $4\pi^2\xi^2$"
    b.caption = r"the multiplier of $E(\Omega)$"

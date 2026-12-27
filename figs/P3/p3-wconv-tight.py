"""P3, Chapter 5, fig:wconv-tight. A tight family of normal laws, and a family that is not tight.

Panel (a) draws the densities of N(m, s^2) for m = -1, 0, 1 and s = 0.5, 1, 1.5, with the interval
K = [-a, a], a = 1 + 1.5 * 1.96, shaded. Each of the nine laws puts at most 0.05 of its mass outside K. Panel (b)
draws the densities of N(n, 1) for n = 0, ..., 4: each interval [-a, a] loses almost all the mass of N(n, 1) for
large n. The program checks the mass outside K for each law of panel (a).
"""

import math

from mhb.figlib import FULL, figure

A = 1 + 1.5 * 1.96


def Phi(x):
    return 0.5 * math.erfc(-x / math.sqrt(2))


def dens(m, s):
    return lambda x: math.exp(-(x - m) ** 2 / (2 * s * s)) / (s * math.sqrt(2 * math.pi))


LAWS = [(m, s) for m in (-1, 0, 1) for s in (0.5, 1, 1.5)]
OUT = max(1 - Phi((A - m) / s) + Phi((-A - m) / s) for m, s in LAWS)
assert OUT < 0.05

ALT = ("Two panels of bell curves. (a) Nine bell curves of different centres and widths, with almost all of their "
       "mass inside a shaded interval from about -3.9 to 3.9. (b) Five bell curves of equal width with centres 0, 1, "
       "2, 3 and 4 that move to the right.")


@figure("p3-wconv-tight", size=(FULL, 2.0), panels=2, share=False, aspect="auto", alt=ALT)
def tight(a, b):
    a.axes(-6, 6, 0, 0.85, xlabel="x", ylabel="", xticks=[-4, -2, 0, 2, 4], yticks=[0.4, 0.8], origin=(-6, 0),
           over=0.6)
    a.region([(-A, 0), (-A, 0.85), (A, 0.85), (A, 0)], color="series2")
    for m, s in LAWS:
        a.function(dens(m, s), -6, 6, n=300, color="series1", width=0.5)
    a.label((A, 0.85), r"K", pos="right", size="footnotesize")
    a.caption = r"$\lvert m \rvert \le 1$, $s \le 1.5$: tight"
    b.axes(-2, 8, 0, 0.85, xlabel="x", ylabel="", xticks=[0, 2, 4, 6], yticks=[0.4, 0.8], origin=(-2, 0),
           over=0.6)
    for n in range(5):
        b.function(dens(n, 1), -2, 8, n=300, color="series1", width=0.5)
    b.caption = r"$N(n, 1)$: not tight"

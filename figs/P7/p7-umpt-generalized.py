"""P7, Chapter 4, fig:umpt-generalized. (a) The ratio exp(x - 1/2) of N(1, 1) to N(0, 1) and the line through its points
above -1.960 and 1.960. (b) The ratio of the density of N(0, 1) to the sum of the densities of N(-1, 1) and N(1, 1)
near 0, and the height k of the test with the chance 0.05 under the last two laws. The program finds the constants.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure


def cdf(x):
    return 0.5 * math.erfc(-x / math.sqrt(2))


def bisect(f, lo, hi):
    for _ in range(80):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if f(mid) < 0 else (lo, mid)
    return lo


Z = bisect(lambda z: cdf(z) - 0.975, 0, 5)
K1 = math.exp(-0.5) * math.cosh(Z)
K2 = math.exp(-0.5) * math.sinh(Z) / Z
assert abs(Z - 1.960) < 5e-4 and abs(K1 - 2.196) < 5e-4 and abs(K2 - 1.077) < 5e-4
for s in (-Z, Z):
    assert abs(math.exp(s - 0.5) - K1 - K2 * s) < 1e-12

C = bisect(lambda c: cdf(c - 1) - cdf(-c - 1) - 0.05, 0, 2)


def ratio(x):
    return math.exp(0.5) / (2 * math.cosh(x))


K = ratio(C)
assert abs(C - 0.1033) < 5e-5 and abs(K - 0.820) < 5e-4

ALT = ("(a) A convex increasing curve and a straight line that meet at the two points x = -1.96 and x = 1.96. The curve is "
       "below the line between them and above it outside. (b) A curve with its top 0.824 at x = 0 and a horizontal line "
       "at the height 0.820. The curve is above the line in a tinted strip from -0.103 to 0.103.")


@figure("p7-umpt-generalized", size=(FULL, 2.0), panels=2, share=False, aspect="auto", alt=ALT)
def generalized(a, b):
    a.axes(-3, 2.7, -1, 8, xlabel="x", ylabel="", xticks=[-1.96, 1.96], yticks=[4, 6], over=0.3, zero="",
           xticklabels=["-z", "z"])
    a.curve([(float(x), math.exp(x - 0.5)) for x in np.linspace(-3, 2.55, 111)])
    a.segment((-2.8, K1 - 2.8 * K2), (2.7, K1 + 2.7 * K2), color="ink", width=0.9)
    for s in (-Z, Z):
        a.helper((s, 0), (s, math.exp(s - 0.5)))
        a.point((s, math.exp(s - 0.5)))
    a.label((2.45, 7.0), "e^{x - 1/2}", pos="left", color="accent", size="footnotesize")
    a.label((-0.5, K1 - 0.5 * K2), "k_1 + k_2 x", pos="above left", size="footnotesize")
    a.caption = "a line and a convex curve"
    b.region([(-C, 0.74), (C, 0.74), (C, 0.83), (-C, 0.83)])
    b.axes(-0.45, 0.45, 0.74, 0.83, xlabel="x", ylabel="", xticks=[-0.4, -0.2, 0, 0.2, 0.4], yticks=[0.76, 0.78, 0.8, 0.82],
           origin=(-0.45, 0.74), over=0.006, zero="")
    b.curve([(float(x), ratio(float(x))) for x in np.linspace(-0.45, 0.45, 91)])
    b.segment((-0.45, K), (0.45, K), color="ink", width=0.9)
    b.label((0.42, K), "k", pos="above", size="footnotesize")
    b.label((0.225, 0.8085), "f_0/(f_1 + f_2)", pos="right", color="accent", size="footnotesize")
    b.caption = "a ratio and its cut"

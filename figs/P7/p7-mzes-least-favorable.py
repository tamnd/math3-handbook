"""P7, Chapter 5, fig:mzes-least-favorable. The least favorable density of Huber's theorem for the share 0.1 of wrong data and
the standard normal density, as logarithms with the base 10. The program solves the equation for k and checks the mass 1.
"""

import math

from mhb.figlib import WIDE, figure

EPS = 0.1


def cdf(x):
    return 0.5 * math.erfc(-x / math.sqrt(2))


def density(x):
    return math.exp(-x * x / 2) / math.sqrt(2 * math.pi)


lo, hi = 0.1, 5.0
for _ in range(100):
    mid = (lo + hi) / 2
    lo, hi = (mid, hi) if 2 * density(mid) / mid - 2 * cdf(-mid) > EPS / (1 - EPS) else (lo, mid)
K = (lo + hi) / 2


def least(x):
    x = abs(x)
    return (1 - EPS) * (density(x) if x <= K else density(K) * math.exp(-K * (x - K)))


assert abs(K - 1.140) < 5e-4
assert abs(sum(least(-40 + 0.001 * i) * 0.001 for i in range(80001)) - 1) < 1e-6
assert all(least(0.01 * i) >= (1 - EPS) * density(0.01 * i) - 1e-15 for i in range(1000))

ALT = ("Two curves with their tops near x = 0, drawn as logarithms. The dashed one is a parabola and falls below 0.0001 before x = 4.5. The solid "
       "one is a little lower in the middle, between two marks at -1.140 and 1.140, and outside it consists of two straight lines "
       "that are still above 0.001 at x = 4.5.")


@figure("p7-mzes-least-favorable", size=(WIDE, 1.9), aspect="auto", alt=ALT)
def least_favorable(c):
    c.axes(-4.6, 4.6, -4, 0, xlabel="x", ylabel="", xticks=[-4, -2, 2, 4], yticks=[-4, -3, -2, -1, 0],
           yticklabels=["10^{-4}", "10^{-3}", "10^{-2}", "10^{-1}", "1"], over=0.2, zero="", origin=(-4.6, -4))
    pts = [-4.05 + 0.05 * i for i in range(163)]
    c.curve([(x, math.log10(density(x))) for x in pts], color="ink", dash="dashed", width=0.9)
    c.curve([(-4.6, math.log10(least(4.6))), (-K, math.log10(least(K)))] + [(x, math.log10(least(x))) for x in pts if abs(x) < K]
            + [(K, math.log10(least(K))), (4.6, math.log10(least(4.6)))])
    for x, lab in ((-K, "-k"), (K, "k")):
        c.helper((x, -4), (x, math.log10(least(x))))
        c.label((x, -4), lab, pos="below", size="footnotesize")

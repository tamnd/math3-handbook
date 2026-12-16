"""N3, Chapter 14, fig:sw-lattice-max.

Two functions f(x) = 0.55 + 0.3 sin(2 pi x) and g(x) = 0.75 - 0.4 x on [0, 1] and their maximum
max(f, g) = (f + g + |f - g|)/2.

The method: the program checks the formula for the maximum on a grid and finds the points where the graphs
cross; there must be at least two, so that the maximum has corners.
"""

import math

from mhb.figlib import FULL, figure


def f(x):
    return 0.55 + 0.3 * math.sin(2 * math.pi * x)


def g(x):
    return 0.75 - 0.4 * x


XS = [j / 4000 for j in range(4001)]
assert all(abs(max(f(x), g(x)) - (f(x) + g(x) + abs(f(x) - g(x))) / 2) < 1e-12 for x in XS)
CROSS = []
for x0, x1 in zip(XS, XS[1:]):
    if (f(x0) - g(x0)) * (f(x1) - g(x1)) <= 0 and f(x1) != g(x1):
        lo, hi = x0, x1
        for _ in range(60):
            m = (lo + hi) / 2
            if (f(lo) - g(lo)) * (f(m) - g(m)) <= 0:
                hi = m
            else:
                lo = m
        CROSS.append((lo + hi) / 2)
assert len(CROSS) == 3
ALT = ("A wave f and a falling line g on [0, 1], both drawn thin. A thick curve follows the higher of the two: it "
       "runs along the wave where the wave is higher and along the line elsewhere, with corners at the points "
       "where they cross.")


@figure("n3-sw-lattice-max", size=(FULL * 0.85, 2.3), aspect="auto", alt=ALT)
def lattice_max(a):
    a.axes(0, 1.05, 0, 1.0, xlabel="x", ylabel="", xticks=[0, 1], yticks=[0.5],
           xticklabels=["0", "1"], yticklabels=[r"\tfrac12"])
    a.function(lambda x: max(f(x), g(x)), 0, 1, n=800, color="series3", width=2.4)
    a.function(f, 0, 1, n=400, color="series1", width=0.8)
    a.function(g, 0, 1, n=50, color="series2", width=0.8)
    for c in CROSS:
        a.point((c, f(c)), r=1.6, color="ink")
    a.label((0.25, f(0.25)), "f", pos="above", size="footnotesize", color="series1")
    a.label((0.05, g(0.05)), "g", pos="above right", size="footnotesize", color="series2")
    a.label((0.7, g(0.7)), r"\max(f, g)", pos="above", size="footnotesize", color="series3")

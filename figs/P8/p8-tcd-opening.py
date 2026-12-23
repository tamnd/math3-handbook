"""P8, Chapter 4, fig:tcd-opening. The number of ones of a random vertex of the cube, and two distances to a level.

The cube is {0, 1}^n with n = 10^4, and A is the set of the vertices with at most n/2 ones. Panel (a) draws the binomial
law of the number of ones and shades the part from 5100 on. Panel (b) draws the Euclidean distance from a vertex with j
ones to A, sqrt(j - n/2), and to the convex hull of A, (j - n/2)/sqrt(j). The program checks the numbers of the caption.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

N = 10_000
HALF = N // 2


def law(j):
    return math.exp(math.lgamma(N + 1) - math.lgamma(j + 1) - math.lgamma(N - j + 1) - N * math.log(2))


def far(j):
    return math.sqrt(max(j - HALF, 0))


def hull(j):
    return max(j - HALF, 0) / math.sqrt(j)


assert math.isclose(sum(law(j) for j in range(5100, N + 1)), 0.0233, abs_tol=5e-5)
assert math.isclose(far(5100), 10) and math.isclose(hull(5100), 1.40, abs_tol=5e-3)
# The point of the hull is the vertex with the value 1 - k/m on its m ones.
m, k = 5100, 100
assert math.isclose(math.sqrt(m) * k / m, hull(m))

J = range(4800, 5201, 2)
LAW = [(j, 1000 * law(j)) for j in J]  # in thousandths, a scale that fits the axis
TAIL = [(5100, 0.0)] + [(j, 1000 * law(j)) for j in range(5100, 5201, 2)] + [(5200, 0.0)]
K = np.linspace(0, 200, 161)
FAR = [(4800, 0.0)] + [(HALF + s, far(HALF + s)) for s in K]
HULL = [(4800, 0.0)] + [(HALF + s, hull(HALF + s)) for s in K]

ALT = ("Two panels over the number of ones from 4800 to 5200. (a) A bell curve with its top at 5000 and a small shaded "
       "tail from 5100 on. (b) Two curves that are 0 up to 5000. The solid one rises like a root to 10 at 5100 and to "
       "14 at 5200. The dashed one rises slowly to 1.4 at 5100 and to 2.8 at 5200. A thin vertical line at 5100 joins two dots on them.")


@figure("p8-tcd-opening", size=(FULL, 2.1), panels=2, share=False, aspect="auto", alt=ALT)
def opening(a, b):
    a.axes(4800, 5200, 0, 8.8, xlabel=r"\text{ones}", ylabel=r"\text{probability}", xticks=[4900, 5000, 5100],
           xticklabels=["4{,}900", "5{,}000", "5{,}100"], yticks=[4, 8], yticklabels=["0.004", "0.008"],
           origin=(4800, 0), over=0.04)
    a.region(TAIL, color="accent")
    a.curve(LAW, color="ink", width=1.0)
    b.axes(4800, 5200, 0, 15, xlabel=r"\text{ones}", ylabel=r"\text{distance}", xticks=[4900, 5000, 5100],
           xticklabels=["4{,}900", "5{,}000", "5{,}100"], yticks=[5, 10], origin=(4800, 0), over=0.04)
    b.segment((5100, 0), (5100, 10), color="muted", width=0.5)
    b.curve(FAR, color="ink", width=1.1)
    b.curve(HULL, color="accent", width=1.1, dash="dashed")
    b.point((5100, 10), color="ink", r=1.4)
    b.point((5100, hull(5100)), color="accent", r=1.4)
    a.caption = "the number of ones"
    b.caption = "the distance to $A$ and to $K$"

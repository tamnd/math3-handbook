"""G4, Chapter 4, fig:pou-degree.

Two panels for the map F of the circle given on angles by F(theta) = theta + 1.6 sin 2 theta. Its derivative
1 + 3.2 cos 2 theta changes sign four times, so F folds back twice; its values stay in [0, 2 pi], so each value y
has one representative angle there. (a) The graph over [0, 2 pi] with the horizontal lines y_1 = 3 and y_2 = 1.5;
the preimages are filled where F' > 0 and hollow where F' < 0. (b) The domain circle with the same preimages, at the
angles theta, with the signs of F' written next to them and the signed counts in the middle.

The program finds the preimages as alg:pou-degree does: it samples F at m = 4000 angles, reduces F - y to
(-pi, pi], and refines each sign change by bisection. It checks that y_1 has 1 preimage and y_2 has 3, that both
signed counts are 1, that F(theta) - y is 0 at each preimage to 1e-12, and that no critical value of F (found as
the values at the zeros of F') lies within 0.1 of y_1 or y_2, so that both are regular values.
"""

import math

import numpy as np

from mhb.figlib import FULL, figure

Y1, Y2 = 3.0, 1.5
TWO_PI = 2 * math.pi


def F(t):
    return t + 1.6 * math.sin(2 * t)


def dF(t):
    return 1 + 3.2 * math.cos(2 * t)


def reduce(x):
    return (x + math.pi) % TWO_PI - math.pi


def preimages(y, m=4000):
    """The preimages of y with the signs of F' there, as in alg:pou-degree."""
    ts = np.linspace(0, TWO_PI, m + 1)
    out = []
    for a, b in zip(ts[:-1], ts[1:]):
        ga, gb = reduce(F(a) - y), reduce(F(b) - y)
        if ga == 0 or (ga * gb < 0 and abs(ga - gb) < math.pi):
            for _ in range(60):
                c = 0.5 * (a + b)
                if reduce(F(c) - y) * ga > 0:
                    a = c
                else:
                    b = c
            t = 0.5 * (a + b)
            out.append((t, 1 if dF(t) > 0 else -1))
    return out


P1, P2 = preimages(Y1), preimages(Y2)
assert len(P1) == 1 and len(P2) == 3
assert sum(s for _, s in P1) == 1 and sum(s for _, s in P2) == 1
assert all(abs(reduce(F(t) - y)) < 1e-12 for y, P in ((Y1, P1), (Y2, P2)) for t, _ in P)
ZEROS = list((0.5 * math.acos(-1 / 3.2), math.pi - 0.5 * math.acos(-1 / 3.2),
                     math.pi + 0.5 * math.acos(-1 / 3.2), TWO_PI - 0.5 * math.acos(-1 / 3.2)))
assert all(abs(dF(t)) < 1e-12 for t in ZEROS)
assert min(abs(F(t) - y) for t in ZEROS for y in (Y1, Y2)) > 0.1
assert all(0 <= F(t) <= TWO_PI for t in np.linspace(0, TWO_PI, 2001))

ALT = ("Two panels. On the left, the graph of an angle function that rises from 0 to 2 pi but turns back down "
       "twice, with two horizontal lines: the upper line at height 3 meets the graph once, at a rising point, and "
       "the lower line at height 1.5 meets it three times, rising, falling and rising. On the right, a circle "
       "with the same four preimage points marked, labelled with plus and minus signs, and the signed counts, 1 for each value.")

COL = {Y1: "series1", Y2: "series2"}


@figure("g4-pou-degree", size=(FULL, 2.5), panels=2, share=False, ratios=(1.5, 1), alt=ALT)
def degree(a, b):
    a.axes(0, TWO_PI, 0, TWO_PI, xlabel=r"\theta", ylabel=r"F(\theta)", xticks=(0, math.pi, TWO_PI),
           xticklabels=("0", r"\pi", r"2\pi"), yticks=(Y2, Y1, TWO_PI), yticklabels=("y_2", "y_1", r"2\pi"))
    ts = np.linspace(0, TWO_PI, 401)
    a.curve([(t, F(t)) for t in ts], color="ink", width=1.3)
    for y, P in ((Y1, P1), (Y2, P2)):
        a.segment((0, y), (TWO_PI, y), color=COL[y], width=0.9, dash="dashed")
        for t, s in P:
            a.point((t, y), color=COL[y], hollow=s < 0, r=2.2)
    b.circle((0, 0), 1, color="ink", width=0.9)
    for y, P, rad in ((Y1, P1, 1.32), (Y2, P2, 1.32)):
        for t, s in P:
            q = (math.cos(t), math.sin(t))
            b.point(q, color=COL[y], hollow=s < 0, r=2.2)
            b.label((rad * q[0], rad * q[1]), "+" if s > 0 else "-", pos="center", color=COL[y])
    b.text((0, 0.22), r"$y_1$: $+1 = 1$", pos="center", color=COL[Y1])
    b.text((0, -0.22), r"$y_2$: $+1 - 1 + 1 = 1$", pos="center", color=COL[Y2])
    b.view(-1.6, 1.6, -1.6, 1.6)

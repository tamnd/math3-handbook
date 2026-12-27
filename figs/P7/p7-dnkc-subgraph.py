"""P7, Chapter 7, fig:dnkc-subgraph. The set of the points (x, t) with t < f(x) for one function f, and four points, two of
them in the set. The program checks on which side of the graph the points lie.
"""

import math

from mhb.figlib import WIDE, figure


def f(x):
    return 0.55 + 0.75 * math.sin(1.25 * x - 0.4) + 0.25 * math.sin(2.6 * x)


INSIDE = [(1.35, 0.7), (4.4, -0.6)]
OUTSIDE = [(0.35, 1.25), (3.2, 0.9)]
assert all(t < f(x) - 0.2 for x, t in INSIDE) and all(t > f(x) + 0.2 for x, t in OUTSIDE)
XS = [0.05 * i for i in range(121)]
BOTTOM = -1.1
assert min(map(f, XS)) > BOTTOM + 0.2 and max(map(f, XS)) < 1.7

ALT = ("A wavy curve over an interval, and everything below it is shaded, also below the horizontal axis. Two filled points lie "
       "in the shaded set, and two open points lie above the curve.")


@figure("p7-dnkc-subgraph", size=(WIDE, 2.1), aspect="auto", alt=ALT)
def subgraph(c):
    c.region([(x, f(x)) for x in XS] + [(6, BOTTOM), (0, BOTTOM)])
    c.axes(0, 6, BOTTOM, 1.7, xlabel="", ylabel="t", xticks=[], yticks=[], over=0.12, zero="")
    c.curve([(x, f(x)) for x in XS])
    c.label((6.12, 0), "x", pos="right", gap=2)
    for p in INSIDE:
        c.point(p, r=2.2)
    for p in OUTSIDE:
        c.point(p, r=2.2, hollow=True)

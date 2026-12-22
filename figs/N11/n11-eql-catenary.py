"""N11, Chapter 11, fig:eql-catenary. The catenaries through the point (2, 0), their necks and their envelope.

The profile with the number c is r = c cosh((z - z_c)/c) with z_c = c arcosh(2/c). The envelope is the greatest height
over all c, found on a fine grid. The program checks that the largest height of a graph at r = 1 is arcosh 2.
"""

import math

from mhb.figlib import FULL, figure

ALL = [i / 4000 for i in range(1, 4001)]


def neck(c):
    return c * math.acosh(2 / c)


def low(c, r):
    return neck(c) - c * math.acosh(r / c)


def high(c, r):
    return neck(c) + c * math.acosh(r / c)


assert max(ALL, key=lambda c: low(c, 1)) == 1 and abs(low(1, 1) - math.acosh(2)) < 1e-12
TOP = [(r / 50, max(high(2 * c, r / 50) for c in ALL if 2 * c <= r / 50)) for r in range(1, 111) if r <= 100]
for C in (0.2, 0.4, 0.6, 0.8, 1):
    assert all(high(C, r) <= e + 1e-5 for r, e in TOP if r >= C)

ALT = ("Five curves start at the point (2, 0) and rise to the left. The parts for r from 1 to 2 are thick. The "
       "thin parts go on to a leftmost point and then turn back to the right and up. A dashed curve rises from the "
       "origin and touches the thin curves from above.")


@figure("n11-eql-catenary", size=(FULL * 0.8, 3.0), aspect="auto", alt=ALT)
def draw(c):
    c.axes(0, 2.15, 0, 2.7, xlabel="r", ylabel="z", xticks=[1, 2], yticks=[1, 2], over=0.12)
    c.segment((1, 0), (1, 2.6), color="muted", width=0.5, dash="dotted")
    c.path([(0, 0)] + TOP, color="ink", width=0.9, dash="dashed")
    for k in (0.2, 0.4, 0.6, 0.8, 1):
        n = neck(k)
        thin = [k + (1 - k) * (i / 60) ** 2 for i in range(61)]
        rest = [(r, low(k, r)) for r in reversed(thin)] + [(r, high(k, r)) for r in thin[1:]]
        c.path(rest, color="accent", width=0.6)
        c.path([(1 + (i / 60) ** 2, high(k, 1 + (i / 60) ** 2)) for i in range(61)], color="accent", width=0.6)
        c.path([(1 + (i / 80) ** 2, low(k, 1 + (i / 80) ** 2)) for i in range(81)], color="accent", width=1.7)
        c.point((k, n), color="ink", r=1.3)
        side, gap = {1: ("right", 3), 0.6: ("left", 3), 0.2: ("right", 7)}.get(k, ("below right", 3))
        c.label((k, n), "c = 1" if k == 1 else f"{k:g}", pos=side, size="footnotesize", gap=gap)
    c.point((2, 0), color="ink", r=2)

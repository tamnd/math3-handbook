"""P5, Chapter 12, fig:mbch-hull. Two pentagons of the channel with a clash, and what their hull adds.

The output is max(x1, x2), and a fair coin for x1 = x2 = 1. The program computes the three bounds for the chances
(0.5, 0.1) and (0.1, 0.5) of the letter 1.
"""

import math

from mhb.figlib import WIDE, figure, tint


def h(p):
    return 0.0 if p in (0, 1) else -p * math.log2(p) - (1 - p) * math.log2(1 - p)


def bounds(s, t):
    """The three bounds for P(x1 = 1) = s and P(x2 = 1) = t."""
    a = (1 - t) * h(s) + t * (h(1 - s + s / 2) - s)
    b = (1 - s) * h(t) + s * (h(1 - t + t / 2) - t)
    return a, b, h(s + t - 1.5 * s * t) - s * t


A, B, C = bounds(0.5, 0.1)
assert [round(v, 4) for v in (A, B, C)] == [0.9311, 0.3277, 0.9482]
ONE = [(0, 0), (A, 0), (A, C - A), (C - B, B), (0, B)]
TWO = [(y, x) for x, y in ONE]

ALT = ("Axes with the rates of the two senders. Two shaded pentagons overlap near the origin, a flat wide one and a "
       "narrow high one, each the mirror picture of the other. A lighter triangle fills the corner between them, up to "
       "the straight line on which both sloping sides lie. A dashed line from (1, 0) to (0, 1) runs a little outside.")


@figure("p5-mbch-hull", size=(WIDE, 2.9), alt=ALT)
def hull(c):
    c.polygon([(0, 0), (A, 0), (A, C - A), (C - A, A), (0, A)], fill=tint("accent", 0.88), color="accent", width=0.7)
    c.polygon([(0, 0), (A, 0), (A, C - A), (C - B, B), (B, B), (B, C - B), (C - A, A), (0, A)],
              fill=tint("accent", 0.6), color=None)
    for pts in (ONE, TWO):
        c.polygon(pts, color="accent", width=1.1)
    c.segment((1, 0), (0, 1), color="ink", width=0.9, dash="dashed")
    c.axes(0, 1, 0, 1, xlabel="R_1", ylabel="R_2", xticks=[0.5, 1], yticks=[0.5, 1], over=0.12, zero="")
    c.label((0, 0), "0", pos="below left", size="footnotesize")
    c.point((A, C - A), color="accent", r=1.5)
    c.point((C - B, B), color="accent", r=1.5)
    c.point((B, C - B), color="accent", r=1.5)
    c.point((C - A, A), color="accent", r=1.5)
    c.label((0.5, 0.5), "R_1 + R_2 = 1", pos="above right", size="footnotesize")

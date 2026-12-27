"""P5, Chapter 12, fig:mbch-region. The region of two binary symmetric channels with the noises 0.05 and 0.2.

The curve has the points (h(b * p1) - h(p1), 1 - h(b * p2)). The program checks the four marked points and that the
curve lies above the line of the turns.
"""

import math

from mhb.figlib import WIDE, figure, tint


def h(p):
    return 0.0 if p in (0, 1) else -p * math.log2(p) - (1 - p) * math.log2(1 - p)


def star(a, b):
    return a * (1 - b) + (1 - a) * b


P1, P2 = 0.05, 0.2


def pair(b):
    return h(star(b, P1)) - h(P1), 1 - h(star(b, P2))


C1, C2 = 1 - h(P1), 1 - h(P2)
MARKS = (0.05, 0.1, 0.2, 0.3)
assert (round(C1, 4), round(C2, 4)) == (0.7136, 0.2781)
POINTS = [(0.167, 0.222), (0.298, 0.173), (0.492, 0.096), (0.618, 0.042)]
assert [tuple(round(v, 3) for v in pair(b)) for b in MARKS] == POINTS
CURVE = [pair(k / 200) for k in range(101)]
assert all(x / C1 + y / C2 > 1 for x, y in CURVE[1:-1])

ALT = ("Axes with the rate of the strong receiver to the right and the rate of the weak receiver upward. A shaded "
       "region is bounded by a curve that bends outward from (0, 0.278) to (0.714, 0). Four points on the curve have the "
       "labels 0.05, 0.1, 0.2 and 0.3 from left to right. A dashed straight line joins the two ends below the curve.")


@figure("p5-mbch-region", size=(WIDE, 2.5), aspect="auto", alt=ALT)
def region(c):
    c.region([(0, 0)] + CURVE, color="accent", k=0.85)
    c.curve(CURVE, color="accent", width=1.3)
    c.segment((0, C2), (C1, 0), color="ink", width=0.9, dash="dashed")
    c.axes(0, 0.75, 0, 0.3, xlabel="R_1", ylabel="R_2", xticks=[0.2, 0.4, 0.6], yticks=[0.1, 0.2, 0.3],
           over=0.03, zero="")
    c.label((0, 0), "0", pos="below left", size="footnotesize")
    for k, b in enumerate(MARKS):
        c.point(pair(b), rf"\beta = {b:g}" if k == 0 else f"{b:g}", pos="above right", color="accent", lcolor="ink",
                size="footnotesize")

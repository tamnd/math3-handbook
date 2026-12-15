"""N3, Chapter 6, fig:mcon-union-common-point.

Three connected sets of the plane that share the point p: a segment, a circle through p and an arc of a sine
curve. Their union is connected.

The method: the program checks that p lies on each of the three sets.
"""

import math

from mhb.figlib import FULL, figure

P = (0.0, 0.0)
SEG = ((-1.6, -0.7), (1.4, 0.6125))
assert abs(SEG[0][1] / SEG[0][0] - SEG[1][1] / SEG[1][0]) < 1e-12
CEN, RAD = (0.55, 0.55), math.hypot(0.55, 0.55)


def wave(x):
    return 0.45 * math.sin(2.2 * x)


assert abs(wave(P[0]) - P[1]) < 1e-12
ALT = ("A segment, a circle and a wavy curve in three colours, all passing through one marked point p.")


@figure("n3-mcon-union-common-point", size=(FULL * 0.6, 2.0), alt=ALT)
def union(c):
    c.view(-1.9, 1.9, -1.0, 1.45)
    c.segment(*SEG, color="series1", width=1.2)
    c.circle(CEN, RAD, color="series2", width=1.2)
    c.function(wave, -1.7, 1.7, n=200, color="series3", width=1.2)
    c.point(P, r=1.6)
    c.label(P, "p", pos="below right", size="footnotesize")
    c.label(SEG[0], "A_1", pos="left", size="footnotesize", color="series1")
    c.label((CEN[0], CEN[1] + RAD), "A_2", pos="above", size="footnotesize", color="series2")
    c.label((1.7, wave(1.7)), "A_3", pos="right", size="footnotesize", color="series3")

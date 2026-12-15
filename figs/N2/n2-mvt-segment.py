"""N2, Chapter 5, fig:chain-mvt-segment.

A convex open set U (an ellipse), two of its points a and b, the segment [a, b], and a point c = a + tau (b - a) on
it. Below, the interval [0, 1] that the function phi(t) = f(a + t (b - a)) lives on.

The method: the program checks that the ellipse is convex in the sense needed here: the segment from a to b stays
inside, at 101 sample points.
"""

import math

import numpy as np

from mhb.figlib import figure

RX, RY = 2.0, 1.1
A, B = np.array([-1.3, -0.45]), np.array([1.2, 0.55])
TAU = 0.58
C = A + TAU * (B - A)


def inside(p):
    return (p[0] / RX) ** 2 + (p[1] / RY) ** 2 < 1


assert inside(A) and inside(B)
assert all(inside(A + t * (B - A)) for t in np.linspace(0, 1, 101))
ALT = ("A shaded ellipse labelled U with a dashed edge. Inside it two points a and b are joined by a segment, and "
       "a point c lies on the segment, a little past its middle. Below the ellipse a short number line from 0 to "
       "1 shows the point tau that goes to c.")


@figure("n2-mvt-segment", size=(2.9, 2.2), alt=ALT)
def mvt_segment(c):
    s = np.linspace(0, 2 * math.pi, 145)
    edge = [(RX * math.cos(u), RY * math.sin(u)) for u in s]
    c.region(edge)
    c.path(edge, color="accent", width=0.8, dash="dashed", closed=True)
    c.label((-1.5, 0.75), "U", pos="above left", color="accent")
    c.segment(A, B, width=0.9)
    c.point(A, r"\mathbf{a}", pos="left")
    c.point(B, r"\mathbf{b}", pos="right")
    c.point(C, r"\mathbf{c}", pos="above left", color="accent")
    y = -1.75
    c.segment((-1.0, y), (1.0, y), width=0.7)
    c.tick((-1.0, y))
    c.tick((1.0, y))
    c.label((-1.0, y), "0", pos="below", size="footnotesize")
    c.label((1.0, y), "1", pos="below", size="footnotesize")
    c.point((-1.0 + 2 * TAU, y), r"\tau", pos="below", color="accent")
    c.arrow((-1.0 + 2 * TAU, y + 0.12), C + np.array([0, -0.13]), color="muted", width=0.5, dash="dashed")

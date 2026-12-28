"""G14, Chapter 7, fig:rrsf-ample. The ample cones of the quadric and of the plane with one point blown up."""

import numpy as np

from mhb.figlib import FULL, figure

R = 2.0
QUADRIC, PLANE = np.array([[0, 1], [1, 0]]), np.array([[1, 0], [0, -1]])


def square(form, v):
    return np.array(v) @ form @ np.array(v)


# the cones are spanned by (1, 0), (0, 1), and by L = (1, 0), L - E = (1, 1) in the coordinates (a, b) of aL - bE
assert square(QUADRIC, (1, 0)) == square(QUADRIC, (0, 1)) == 0 and square(PLANE, (1, 0)) == 1
assert square(PLANE, (1, 1)) == square(PLANE, (1, -1)) == 0
SIDES = [((1, 0), (0, 1)), ((1, 0), (1, 1))]
for form, (u, v) in zip((QUADRIC, PLANE), SIDES):
    assert square(form, np.add(u, v)) > 0

ALT = ("Two planes with the coordinates a and b. Left, the quadric: the ample cone is the whole first quadrant, and its "
       "sides are the dashed axes. Right, the plane with one point blown up: the dashed lines are the two diagonals, and "
       "the ample cone lies between the axis b = 0 and the upper diagonal a = b.")


@figure("g14-rrsf-ample", size=(FULL, 2.6), panels=2, alt=ALT)
def ample(left, right):
    left.region([(0, 0), (R, 0), (R, R), (0, R)], color="series1", k=0.82)
    right.region([(0, 0), (R, 0), (R, R)], color="series1", k=0.82)
    for c in (left, right):
        c.arrow((-0.5, 0), (R + 0.35, 0), color="muted", width=0.8)
        c.arrow((0, -1.1), (0, R + 0.35), color="muted", width=0.8)
        c.label((R + 0.35, 0), "a", pos="right", size="small", color="muted")
        c.label((0, R + 0.35), "b", pos="above", size="small", color="muted")
    left.segment((-0.5, 0), (R + 0.1, 0), color="series2", width=1.3, dash="dashed")
    left.segment((0, -1.1), (0, R + 0.1), color="series2", width=1.3, dash="dashed")
    right.segment((-0.5, -0.5), (R + 0.1, R + 0.1), color="series2", width=1.3, dash="dashed")
    right.segment((-0.5, 0.5), (1.1, -1.1), color="series2", width=1.3, dash="dashed")
    left.arrow((0, 0), (1, 0), width=1.2)
    left.label((1, 0), "F", pos="below", size="small")
    left.arrow((0, 0), (0, 1), width=1.2)
    left.label((0, 1), "G", pos="left", size="small")
    right.arrow((0, 0), (1, 0), width=1.2)
    right.label((1.15, 0), "L", pos="below", size="small")
    right.arrow((0, 0), (1, 1), width=1.2)
    right.label((1, 1), "L - E", pos="above left", size="small")
    right.arrow((0, 0), (0, -1), width=1.2)
    right.label((0, -0.95), "E", pos="left", size="small")
    left.label((1.05, 1.15), r"a, b > 0", pos="center", size="small", color="series1")
    right.label((1.55, 0.5), r"a > b > 0", pos="center", size="small", color="series1")

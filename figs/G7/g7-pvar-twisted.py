"""G7, Chapter 2, fig:pvar-twisted. The curve (t, t^2, t^3) in a box, with its shadows on two walls and the floor.

The program checks the equations of the three shadows, x2 = x1^2, x3 = x1^3 and x3^2 = x2^3, at the drawn points.
"""

import numpy as np

from mhb.figlib import figure, style

t = np.linspace(-1, 1, 161)
C = np.c_[t, t ** 2, t ** 3]
x1, x2, x3 = C.T
assert np.allclose(x2, x1 ** 2) and np.allclose(x3, x1 ** 3) and np.allclose(x3 ** 2, x2 ** 3)
LO, HI = np.array((-1.25, -0.25, -1.25)), np.array((1.25, 1.25, 1.25))
assert (C > LO).all() and (C < HI).all()

ALT = ("A box in space with coordinates x1, x2, x3. A thick curve starts at the lower left, runs through the origin, and "
       "ends at the upper right. Grey shadow curves lie on the floor, a parabola, on the back wall, the graph of a "
       "cubic, and on the left wall, a curve with a cusp. Thin dashed lines join one point of the curve to its shadows.")


def flat(P, axis, value):
    Q = np.array(P, float)
    Q[..., axis] = value
    return Q


@figure("g7-pvar-twisted", size=(4.2, 3.0), view=(-58, 22), alt=ALT)
def twisted(cv):
    a, b, c = LO
    A, B, D = HI
    for wall in ([(a, b, c), (A, b, c), (A, B, c), (a, B, c)], [(a, B, c), (A, B, c), (A, B, D), (a, B, D)],
                 [(a, b, c), (a, B, c), (a, B, D), (a, b, D)]):
        cv.path(wall, color="light", width=style.CTRL, closed=True, fill="muted!5")
    for axis, value in ((2, c), (1, B), (0, a)):
        cv.path(flat(C, axis, value), color="muted", width=style.VECTOR)
        p = np.array((0.75, 0.75 ** 2, 0.75 ** 3))
        cv.path([p, flat(p, axis, value)], color="muted", width=style.CONSTR, dash="dashed")
        cv.point(flat(p, axis, value), color="muted", r=1.3)
    cv.curve(C, color="accent", width=1.5)
    cv.point((0.75, 0.75 ** 2, 0.75 ** 3))
    cv.label((0, b, c), "x_1", pos="below", gap=4)
    cv.label((A, (b + B) / 2, c), "x_2", pos="below right", gap=3)
    cv.label((a, b, 0), "x_3", pos="left", gap=4)

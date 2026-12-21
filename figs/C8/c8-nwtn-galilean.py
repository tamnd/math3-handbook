"""C8, Chapter 1, fig:nwtn-galilean. One motion seen from two inertial frames.

A stone moves in the plane with x(t) = (t, 2t - t^2/2) in the frame K, under the constant acceleration (0, -1).
The frame K' moves with the velocity u = (1.5, 0) and has the same origin at t = 0, so the Galilean change of
coordinates is x' = x - u t. In K' the stone moves with x'(t) = (-0.5 t, 2t - t^2/2). The two paths differ, but the
program asserts that the second differences of the positions at the times 0, 0.5, ..., 4 are the same in the two
frames, and equal to (0, -1) h^2: the acceleration, and so the force, does not depend on the inertial frame.
"""

import numpy as np

from mhb.figlib import figure, style

U = np.array([1.5, 0.0])
H = 0.5
TS = np.arange(0, 4 + 1e-9, H)


def pos(t):
    return np.array([t, 2 * t - t * t / 2])


X = np.array([pos(t) for t in TS])
XP = np.array([pos(t) - U * t for t in TS])
for Y in (X, XP):
    d2 = Y[2:] - 2 * Y[1:-1] + Y[:-2]
    assert np.max(np.abs(d2 - np.array([0.0, -1.0]) * H * H)) < 1e-12
FINE = np.linspace(0, 4, 201)

ALT = ("Two panels. On the left, in the frame K, the dots of a stone at equal times lie on a wide arch from the origin "
       "to the right. On the right, in the frame K' that moves to the right, the same dots lie on a narrow arch that "
       "leans to the left. At three of the dots in each panel a short arrow points straight down: the acceleration "
       "is the same in both frames.")


def panel(c, path, dots, name):
    c.axes(-2.4, 4.4, 0, 2.4, xlabel="", ylabel="", xticks=(), yticks=(), zero="", over=0.3)
    c.curve([tuple(q) for q in path], width=style.CURVE)
    for q in dots:
        c.point(tuple(q), color="ink", r=1.5)
    for k in (2, 4, 6):
        q = dots[k]
        c.arrow(tuple(q), (q[0], q[1] - 0.55), color="ink", width=style.VECTOR)
    c.text((-2.2, 2.5), name, pos="right")


@figure("c8-nwtn-galilean", size=(5.3, 1.9), panels=2, alt=ALT)
def galilean(a, b):
    panel(a, [pos(t) for t in FINE], X, "frame K")
    panel(b, [pos(t) - U * t for t in FINE], XP, "frame K'")

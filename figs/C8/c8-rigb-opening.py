"""C8, Chapter 6, fig:rigb-opening. A box thrown about its middle axis, at four times.

The box has the sides 1.5, 1, 0.3 along the axes 1, 2, 3, so by eq:rigb-box its moments are proportional to 1.09, 2.34
and 3.25, and the second axis is the middle one. The start is Omega = (0.03, 1, 0), a turning point of Omega_2, and R(0)
takes M(0) to the vertical. The program moves Omega and R by alg:rigb-lie-step. It asserts that R M stays vertical, and
that the middle axis R e_2 is within 3 degrees of the vertical at t = 0 and of the opposite direction at t = T_f. The
two pictures between are the times when this axis makes the angles 65 and 115 degrees with the vertical.
"""

import math

import numpy as np
from rigbkit import DEG, box_faces, flip_time, free, to_vertical

from mhb.figlib import figure, style
from mhb.figlib.tikz import tint

SIDES = np.array([1.5, 1.0, 0.3])
I = np.array([SIDES[1] ** 2 + SIDES[2] ** 2, SIDES[2] ** 2 + SIDES[0] ** 2, SIDES[0] ** 2 + SIDES[1] ** 2])
assert np.allclose(I, (1.09, 2.34, 3.25))
W0 = np.array([0.03, 1.0, 0.0])
TF = flip_time(I, W0)
N = 6000
WS, RS = free(I, W0, to_vertical(I * W0), TF / N, N)
UP = np.array([R @ (I * w) for R, w in zip(RS, WS)]) / np.linalg.norm(I * W0)
assert np.abs(UP - [0, 0, 1]).max() < 1e-5
TILT = np.degrees(np.arccos(np.clip(RS[:, 2, 1], -1, 1)))
assert TILT[0] < 3 and TILT[-1] > 177
K1 = int(np.argmax(TILT > 65))
K2 = int(np.argmax(TILT > 115))
KS = (0, K1, K2, N)

ALT = ("Four pictures of a flat box in a row. An arrow is fixed in the box along its axis of middle length. At t = 0 it "
       "points up, along the dashed vertical direction of M_s. In the second and third picture it is tilted by 65 and "
       "115 degrees, and at the time T_f it points down.")


@figure("c8-rigb-opening", size=(5.3, 1.9), view=(-62, 16), alt=ALT)
def opening(c):
    c.P(np.zeros(3))
    cam = c.camera
    light = 0.5 * cam.eye - 0.35 * cam.right + 0.8 * cam.up
    light /= np.linalg.norm(light)
    for m, k in enumerate(KS):
        at, R = 2.15 * m * cam.right, RS[k]
        d = R[:, 1]
        c.path([at + [0, 0, -1.15], at + [0, 0, 1.15]], color="muted", width=style.CTRL, dash="dashed")

        def arrow():
            c.arrow(at + 0.5 * d, at + 1.1 * d, color="accent", width=1.2)

        def box():
            for q, n in box_faces(at, R, SIDES, cam.eye):
                c.path(q, closed=True, color="ink", width=style.CONSTR, fill=tint("ink", 0.92 - 0.25 * max(0, n @ light)))

        if d @ cam.eye > 0:
            box()
            arrow()
        else:
            arrow()
            box()
        s = (r"t = 0", f"t = {k / N:.2f}\\,T_f", f"t = {k / N:.2f}\\,T_f", r"t = T_f")[m]
        c.label(at + [0, 0, -1.2], s, pos="below", size="footnotesize", gap=3)
    c.label(2.15 * c.camera.right + [0, 0, 1.15], r"\mathbf{M}_s", pos="above", size="footnotesize", gap=3)
